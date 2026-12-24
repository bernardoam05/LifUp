package com.lifup.app.domain

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.ZoneId
import kotlin.math.roundToInt
import kotlin.random.Random

class PairsTest {
    private val zone = ZoneId.of("Europe/Lisbon")
    private val content = Content.load { File("src/main/assets/content/$it").readText() }
    private val def = content.quests.first { PairRules.eligible(it) && !it.optional }

    private fun at(text: String, z: ZoneId = zone) = LocalDateTime.parse(text).atZone(z).toInstant().toEpochMilli()
    private fun run(state: GameState, time: String, action: Tx.() -> Unit = {}) = Engine.run(state, Ctx(content, at(time), zone, Random(1)), action = action)

    private fun pair(kind: PairRepeat = PairRepeat.DAILY, start: String = "2026-11-11", joined: Boolean = true, days: List<Int> = emptyList(), every: Int = 2) = PairQuest(
        id = "p1", defId = def.id, recurrence = PairRecurrence(kind, days, every), tz = "Europe/Lisbon", start = start,
        creator = true, myUid = "ana", secret = PairLink.newSecret(),
        partnerUid = if (joined) "rui" else null, partnerName = if (joined) "Rui" else "", invite = if (joined) null else "ABCDEFGH",
    )

    private fun withPair(p: PairQuest = pair(), time: String = "2026-11-11T09:00") = run(GameState(onboarded = true), time) { addPair(p) }
    private fun GameState.p() = pairs.first()
    private fun mark(time: String) = PartnerMark(at(time), 40)
    private fun toasts(s: GameState) = s.rewards.filterIsInstance<Reward.Toast>().map { it.kind }

    @Test fun `recurrences pick the right days`() {
        val d = LocalDate.parse("2026-11-11") // a Wednesday
        assertTrue(pair(PairRepeat.ONCE).isCycleDay(d))
        assertFalse(pair(PairRepeat.ONCE).isCycleDay(d.plusDays(1)))
        assertFalse(pair(PairRepeat.DAILY).isCycleDay(d.minusDays(1)))
        val weekly = pair(PairRepeat.WEEKLY, days = listOf(1, 3, 5))
        assertEquals(listOf(true, false, true, false, false, true), (0L..5L).map { weekly.isCycleDay(d.plusDays(it)) })
        val every3 = pair(PairRepeat.EVERY, every = 3)
        assertEquals(listOf(true, false, false, true), (0L..3L).map { every3.isCycleDay(d.plusDays(it)) })
        assertNull(pair(PairRepeat.ONCE).nextCycle(at("2026-11-12T10:00")))
        assertEquals(LocalDate.parse("2026-11-13"), weekly.nextCycle(at("2026-11-12T10:00")))
    }

    @Test fun `the deadline is the creator's midnight, wherever the partner is`() {
        val p = pair().copy(tz = "America/New_York")
        assertEquals(at("2026-11-12T00:00", ZoneId.of("America/New_York")), p.deadline("2026-11-11"))
        // 03:00 in Lisbon is still the 10th in New York.
        assertEquals(LocalDate.parse("2026-11-10"), p.copy(start = "2026-11-01").cycleAt(at("2026-11-11T03:00")))
    }

    @Test fun `deciding a cycle`() {
        val dl = at("2026-11-12T00:00")
        fun decide(done: Boolean, mark: PartnerMark?, now: String, lastRead: Long = 0) = PairRules.decide(done, mark, dl, at(now), lastRead)
        assertNull(decide(true, null, "2026-11-11T23:00"))
        assertEquals(PairOutcome.MISSED, decide(false, null, "2026-11-12T00:10"))
        assertEquals(PairOutcome.BOTH, decide(true, mark("2026-11-11T22:00"), "2026-11-12T00:10"))
        assertEquals(PairOutcome.UNKNOWN, decide(true, mark("2026-11-12T08:30"), "2026-11-12T09:00"))
        // No sign of the partner: wait for a read after the quota reset (08:00 in Lisbon) before blaming them.
        assertNull(decide(true, null, "2026-11-12T00:10", lastRead = at("2026-11-12T00:06")))
        val final = PairRules.finalCheckAt(dl)
        assertEquals(at("2026-11-12T08:30"), final)
        assertEquals(PairOutcome.PARTNER_MISSED, decide(true, null, "2026-11-12T08:40", lastRead = final + 1))
        assertEquals(PairOutcome.UNKNOWN, decide(true, null, "2026-11-13T12:01"))
    }

    @Test fun `today's part appears once the partner is in, and pays like a mission`() {
        var s = withPair(pair(joined = false))
        assertTrue(s.p().parts.isEmpty())
        s = run(s, "2026-11-11T10:00") { pairRead("p1", "rui", "Rui", emptyMap(), gone = false) }
        val part = s.p().parts.single()
        assertEquals("2026-11-11", part.cycle)
        assertNull(s.p().invite)
        val completed = s.count(StatKey.QUESTS_COMPLETED)
        s = run(s, "2026-11-11T18:00") { completePairPart("p1") }
        val done = s.p().parts.single()
        assertNotNull(done.doneAt)
        assertTrue(done.xpGained > 0)
        assertEquals(completed + 1, s.count(StatKey.QUESTS_COMPLETED))
        assertFalse(done.sent)
        // Twice does nothing.
        val again = run(s, "2026-11-11T18:01") { completePairPart("p1") }
        assertEquals(completed + 1, again.count(StatKey.QUESTS_COMPLETED))
        assertEquals(done, again.p().parts.single())
    }

    @Test fun `both kept - the bonus comes once the partner shows up`() {
        var s = run(withPair(), "2026-11-11T18:00") { completePairPart("p1") }
        val part = s.p().parts.single()
        s = run(s, "2026-11-12T00:06") { pairRead("p1", "rui", "Rui", mapOf("2026-11-11" to mark("2026-11-11T21:00")), gone = false) }
        assertEquals(PairOutcome.BOTH, s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertTrue(ToastKind.PAIR_BOTH in toasts(s))
        val bonus = s.rewards.filterIsInstance<Reward.Toast>().first { it.kind == ToastKind.PAIR_BOTH }.arg.split(':')
        assertEquals((part.goldGained * PairRules.BONUS).roundToInt(), bonus[2].toInt())
        assertEquals(1, s.p().streak)
        assertEquals(1, s.pairSync.bonusUsed)
    }

    @Test fun `partner missed - cut only after the read past the quota reset`() {
        var s = run(withPair(pair().copy(streak = 1)), "2026-11-11T18:00") { completePairPart("p1") }
        val gained = s.p().parts.single().goldGained
        s = run(s, "2026-11-12T00:06") { pairRead("p1", "rui", "Rui", emptyMap(), gone = false) }
        assertNull(s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        val gold = s.player.gold
        s = run(s, "2026-11-12T08:40") { pairRead("p1", "rui", "Rui", emptyMap(), gone = false) }
        assertEquals(PairOutcome.PARTNER_MISSED, s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertEquals(gold - (gained * PairRules.CUT).roundToInt(), s.player.gold)
        assertEquals(0, s.p().streak)
    }

    @Test fun `a missed part only costs resources when a pair streak was active`() {
        var grace = withPair(pair().copy(streak = 0)).let { it.copy(daily = it.daily.copy(rest = true)) }
        val graceXp = grace.player.xp
        val graceGold = grace.player.gold
        grace = run(grace, "2026-11-12T00:06")
        assertEquals(PairOutcome.MISSED, grace.p().parts.first().outcome)
        assertEquals(graceXp, grace.player.xp)
        assertEquals(graceGold, grace.player.gold)
        assertTrue(ToastKind.PAIR_MISSED_GRACE in toasts(grace))

        var staked = withPair(pair().copy(streak = 3)).let { it.copy(daily = it.daily.copy(rest = true)) }
        val stakedXp = staked.player.xp
        val stakedGold = staked.player.gold
        staked = run(staked, "2026-11-12T00:06")
        assertTrue(staked.player.xp < stakedXp || staked.player.gold < stakedGold)
        assertEquals(0, staked.p().streak)
        assertTrue(ToastKind.PAIR_MISSED in toasts(staked))
    }

    /** Plays daily cycles from 2026-11-11 on one phone: "b" both kept, "m" I missed, "p" the partner missed. */
    private fun play(start: PairQuest, cycles: String, from: GameState? = null, first: Int = 0): GameState {
        val d0 = LocalDate.parse("2026-11-11")
        var s = from ?: withPair(start)
        cycles.forEachIndexed { n, c ->
            val day = d0.plusDays((first + n).toLong())
            if (c != 'm') s = run(s, "${day}T18:00") { completePairPart("p1") }
            val marks = if (c == 'p') emptyMap() else mapOf("$day" to mark("${day}T21:00"))
            // A read past the quota reset settles whatever the cycle came to.
            s = run(s, "${day.plusDays(1)}T09:00") { pairRead("p1", "rui", "Rui", marks, gone = false) }
        }
        return s
    }

    @Test fun `a broken pair streak comes back when both keep the next cycle, the same on both phones`() {
        val broken = play(pair().copy(streak = 12), "m")
        assertEquals(0, broken.p().streak)
        assertEquals(12, broken.p().heldStreak)
        assertTrue(ToastKind.PAIR_STREAK_HELD in toasts(broken))
        val mine = play(pair().copy(streak = 12), "mb")
        val theirs = play(pair().copy(streak = 12), "pb") // the same two days on the partner's phone
        for (s in listOf(mine, theirs)) {
            assertEquals(13, s.p().streak)
            assertEquals(0, s.p().heldStreak)
            assertEquals("2026-11-12", s.p().recoveredOn)
            assertTrue(ToastKind.PAIR_STREAK_BACK in toasts(s))
        }
        assertEquals(13, mine.bestPairStreak)
    }

    @Test fun `missing the recovery cycle loses the pair streak for good, at no further cost`() {
        val broken = play(pair().copy(streak = 12), "m").let { it.copy(daily = it.daily.copy(rest = true)) }
        val lost = play(pair(), "m", from = broken, first = 1)
        assertEquals(0, lost.p().heldStreak)
        assertTrue(ToastKind.PAIR_MISSED_GRACE in toasts(lost))
        assertEquals(1, play(pair(), "b", from = lost, first = 2).p().streak)
    }

    @Test fun `a pair streak comes back once every seven days`() {
        // Back on the 12th; broken again on the 13th: too soon.
        assertEquals(0, play(pair().copy(streak = 12), "mbm").p().heldStreak)
        // Broken on the 19th, seven days after: on hold again.
        assertEquals(19, play(pair().copy(streak = 12), "mb" + "bbbbbb" + "p").p().heldStreak)
    }

    @Test fun `a short streak just starts over, and leaving drops the one on hold`() {
        assertEquals(0, play(pair().copy(streak = 1), "m").p().heldStreak)
        val left = run(play(pair().copy(streak = 12), "m"), "2026-11-12T10:00") { pairPartnerLeft("p1") }
        assertEquals(0, left.p().heldStreak)
    }

    @Test fun `an unknown cycle keeps the chance for the next one`() {
        val broken = play(pair().copy(streak = 12), "m")
        var s = run(broken, "2026-11-12T18:00") { completePairPart("p1") }
        // The partner's completion only reached the server after the deadline: x1, nobody to blame.
        s = run(s, "2026-11-13T09:00") { pairRead("p1", "rui", "Rui", mapOf("2026-11-12" to mark("2026-11-13T01:00")), gone = false) }
        assertEquals(12, s.p().heldStreak)
        assertEquals(13, play(pair(), "b", from = s, first = 2).p().streak)
    }

    @Test fun `recurring pair records its best streak and one-off pairs do not`() {
        var recurring = run(withPair(pair().copy(streak = 2)), "2026-11-11T18:00") { completePairPart("p1") }
        recurring = run(recurring, "2026-11-12T00:06") {
            pairRead("p1", "rui", "Rui", mapOf("2026-11-11" to mark("2026-11-11T21:00")), gone = false)
        }
        assertEquals(3, recurring.bestPairStreak)
        assertEquals("Rui", recurring.bestPairPartner)
        assertEquals(1, recurring.achievements["pair_streak"])

        var once = run(withPair(pair(PairRepeat.ONCE)), "2026-11-11T18:00") { completePairPart("p1") }
        once = run(once, "2026-11-12T00:06") {
            pairRead("p1", "rui", "Rui", mapOf("2026-11-11" to mark("2026-11-11T21:00")), gone = false)
        }
        assertEquals(0, once.bestPairStreak)
        assertEquals(0L, once.count(StatKey.PAIR_CYCLES))
    }

    @Test fun `no answer for 36 hours counts as x1`() {
        var s = run(withPair(), "2026-11-11T18:00") { completePairPart("p1") }
        s = run(s, "2026-11-13T12:30")
        assertTrue(ToastKind.PAIR_UNKNOWN in toasts(s))
        assertFalse(ToastKind.PAIR_CUT in toasts(s))
    }

    @Test fun `a link counts as proof when the cloud can't be read`() {
        var s = run(withPair(), "2026-11-11T18:00") { completePairPart("p1") }
        s = run(s, "2026-11-11T22:00") { pairLinkMark("p1", "2026-11-11", PartnerMark(at("2026-11-11T21:55"), 40, viaLink = true)) }
        s = run(s, "2026-11-12T00:10")
        assertEquals(PairOutcome.BOTH, s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
    }

    @Test fun `missing your own part costs like a missed mission`() {
        var s = withPair(pair().copy(streak = 1))
        val part = s.p().parts.single()
        val gold = s.player.gold
        s = run(s, "2026-11-12T00:10")
        assertEquals(PairOutcome.MISSED, s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertTrue(ToastKind.PAIR_MISSED in toasts(s))
        assertTrue(part.gold > 0)
        assertTrue(s.player.gold <= gold - (part.gold * Rules.lossMultiplier(Rigor.NORMAL) * 0.5).toInt())
    }

    @Test fun `a one-off pair ends after its cycle and leaving never cuts`() {
        var s = run(withPair(pair(PairRepeat.ONCE)), "2026-11-11T18:00") { completePairPart("p1") }
        s = run(s, "2026-11-11T19:00") { leavePair("p1") }
        assertTrue(s.p().ended)
        s = run(s, "2026-11-12T00:10")
        assertEquals(PairOutcome.UNKNOWN, s.p().parts.first().outcome)
        assertFalse(ToastKind.PAIR_CUT in toasts(s))
        s = run(s, "2026-11-12T00:11") { dropPair("p1") }
        assertTrue(s.pairs.isEmpty())
    }

    @Test fun `coming back under a new id keeps the pair and tells the pause again`() {
        var s = withPair(pair().copy(sentCycles = listOf("2026-11-10"), pauseSent = "2026-11-20/2026-11-25"))
        s = run(s, "2026-11-11T10:00") { pairReclaimed("p1", "ana2", null) }
        assertEquals("ana2", s.p().myUid)
        assertEquals("rui", s.p().partnerUid)
        assertTrue(s.p().sentCycles.isEmpty())
        assertEquals(null, s.p().pauseSent)
        assertFalse(s.p().ended)
    }

    @Test fun `one pair without CoreQuest+, three with it`() {
        var s = run(GameState(onboarded = true), "2026-11-11T09:00") { addPair(pair().copy(id = "p0")) }
        assertFalse(s.canAddPair())
        s = s.copy(plus = true)
        assertTrue(s.canAddPair())
        repeat(2) { i -> s = run(s, "2026-11-11T09:00") { addPair(pair().copy(id = "p${i + 1}")) } }
        assertFalse(s.canAddPair())
    }

    @Test fun `each their own draws a different mission per partner`() {
        val ana = pair().copy(defId = PairRules.EACH)
        val rui = ana.copy(myUid = "rui", creator = false)
        val s = GameState(onboarded = true)
        val days = (11..24).map { "2026-11-%02d".format(it) }
        val differ = days.count { s.pairDefFor(ana, it, content)!!.id != s.pairDefFor(rui, it, content)!!.id }
        assertTrue("partners usually differ: $differ of ${days.size}", differ > days.size / 2)
        assertEquals(s.pairDefFor(ana, "2026-11-11", content)!!.id, s.pairDefFor(ana, "2026-11-11", content)!!.id)
    }

    @Test fun `each their own only draws from this players active pair pool`() {
        val only = content.quests.first { PairRules.eligible(it) && !it.optional }
        val disabled = content.quests.filter { PairRules.eligible(it) && it.id != only.id }.map { it.id }.toSet()
        val s = GameState(onboarded = true, disabledDefIds = disabled)
        val picked = s.pairDefFor(pair().copy(defId = PairRules.EACH), "2026-11-11", content)
        assertEquals(only.id, picked?.id)
    }

    @Test fun `each their own includes local custom missions but shared modes do not`() {
        val custom = def.copy(id = "custom_pair", title = plainText("My mission"))
        val builtIns = content.quests.filter { PairRules.eligible(it) }.map { it.id }.toSet()
        val s = GameState(onboarded = true, customDefs = listOf(custom), disabledDefIds = builtIns)
        assertEquals(custom.id, s.pairDefFor(pair().copy(defId = PairRules.EACH), "2026-11-11", content)?.id)
        assertTrue(s.pairDefs(content).none { it.id == custom.id })
    }

    @Test fun `links round-trip, and a changed or foreign one fails`() {
        val secret = PairLink.newSecret()
        val done = PairLink.Done("p1", "2026-11-11", "rui", 40, 1_700_000_000_000)
        val url = PairLink.build(done, secret)
        assertTrue(url.startsWith("https://${PairLink.HOST}${PairLink.PATH}#"))
        val data = url.substringAfter('#')
        assertEquals(done, PairLink.parse(data)?.first)
        assertTrue(PairLink.verify(data, secret))
        assertFalse(PairLink.verify(data, PairLink.newSecret()))
        val forged = PairLink.build(done.copy(at = 1), PairLink.newSecret()).substringAfter('#').substringBefore('.') + "." + data.substringAfter('.')
        assertFalse(PairLink.verify(forged, secret))
        assertNull(PairLink.parse("garbage"))
        assertTrue(PairLink.newInviteCode().matches(Regex("^[A-HJ-NP-Z2-9]{8}$")))
        assertEquals("ABCD2345", PairLink.normalizeCode(" abcd-2345 "))
    }

    @Test fun `the part is a mission - progress counts and reaching the target completes it`() {
        var s = withPair()
        val q = s.pairQuests().single()
        assertEquals(QuestOrigin.PAIR, q.origin)
        assertTrue(s.allQuests.any { it.id == q.id })
        s = run(s, "2026-11-11T10:00") { setProgress(q.id, q.target / 2) }
        assertEquals(q.target / 2, s.pairQuests().single().progress, 0.001)
        assertNull(s.p().parts.single().doneAt)
        s = run(s, "2026-11-11T10:05") { setProgress(q.id, q.target) }
        assertNotNull(s.p().parts.single().doneAt)
        assertEquals(QuestStatus.DONE, s.p().parts.single().quest?.status)
        assertTrue(s.p().parts.single().xpGained > 0)
    }

    @Test fun `a pair mission deals half its earned xp to the boss`() {
        var s = withPair()
        val q = s.p().parts.single().quest!!
        s = s.copy(boss = BossState("2026-11-09", "test", 10_000, 10_000, q.copy(origin = QuestOrigin.BOSS), Long.MAX_VALUE))
        s = run(s, "2026-11-11T10:00") { completePairPart("p1") }
        val part = s.p().parts.single()
        assertEquals((part.xpGained * PairRules.BOSS_SHARE).roundToInt(), 10_000 - s.boss!!.hp)
    }

    @Test fun `parts saved before they were missions get one`() {
        var s = withPair()
        s = s.copy(pairs = s.pairs.map { p -> p.copy(parts = p.parts.map { it.copy(quest = null, doneAt = at("2026-11-11T08:00"), xpGained = 7) }) })
        s = run(s, "2026-11-11T09:30")
        val q = s.p().parts.single().quest
        assertNotNull(q)
        assertEquals(QuestStatus.DONE, q!!.status)
        assertEquals(7, q.xpGained)
    }

    @Test fun `a random pair draws one mission per cycle, the same on both phones`() {
        val p = pair().copy(defId = PairRules.RANDOM)
        val s = GameState(onboarded = true)
        val a = s.pairDefFor(p, "2026-11-11", content)
        val again = s.pairDefFor(p.copy(myUid = "rui", creator = false), "2026-11-11", content)
        assertNotNull(a)
        assertEquals(a!!.id, again!!.id)
        assertTrue(PairRules.eligible(a))
        val week = (11..24).map { s.pairDefFor(p, "2026-11-%02d".format(it), content)!!.id }.toSet()
        assertTrue("draws vary: $week", week.size > 3)
        val withPart = withPair(p)
        assertEquals(a.id, withPart.p().parts.single().quest?.defId)
    }

    @Test fun `when the partner leaves, the pair waits for someone to join again`() {
        var s = run(withPair(), "2026-11-11T18:00") { completePairPart("p1") }
        s = run(s, "2026-11-11T19:00") { pairRead("p1", null, null, emptyMap(), gone = false, partnerLeft = true) }
        val p = s.p()
        assertFalse(p.ended)
        assertFalse(p.joined)
        assertEquals(PairOutcome.UNKNOWN, p.parts.single().outcome)
        assertTrue(ToastKind.PAIR_PARTNER_LEFT in toasts(s))
        // Someone joins with a new code: cycles start again.
        s = run(s, "2026-11-12T09:00") { pairRead("p1", "eva", "Eva", emptyMap(), gone = false) }
        assertTrue(s.p().joined)
        assertEquals("Eva", s.p().partnerName)
        assertTrue(s.p().parts.any { it.cycle == "2026-11-12" && it.outcome == null })
    }

    @Test fun `invite codes come out of whatever was pasted`() {
        val message = "Faz comigo a missão \"Flexões\" no Questborn! Toca para entrar: ${PairLink.joinLink("ABCD2345")} (ou escreve o código ABCD2345)"
        assertEquals("ABCD2345", PairLink.extractCode(message))
        assertEquals("ABCD2345", PairLink.extractCode("abcd 2345"))
        assertEquals("ABCD2345", PairLink.extractCode("Code: ABCD-2345."))
        assertEquals("AB", PairLink.extractCode("ab"))
        assertEquals("ABCD2345", PairLink.joinCodeOf("j-abcd2345"))
        assertNull(PairLink.joinCodeOf("j-ABCD"))
        assertNull(PairLink.joinCodeOf(PairLink.build(PairLink.Done("p", "2026-11-11", "u", 1, 1), PairLink.newSecret()).substringAfter('#')))
    }

    @Test fun `the next wake-up follows the pending work`() {
        val s = run(withPair(), "2026-11-11T18:00") { completePairPart("p1") }
        // Done but not sent: right away.
        assertEquals(at("2026-11-11T18:30"), s.nextPairWake(at("2026-11-11T18:30"), zone))
        val sent = run(s, "2026-11-11T18:31") { pairSent("p1", "2026-11-11") }
        // Then tomorrow's cycle opening, just after midnight.
        assertEquals(at("2026-11-12T00:01"), sent.nextPairWake(at("2026-11-11T18:40"), zone))
    }

    @Test fun `a partner on a pause is not held against the pair`() {
        var s = run(withPair(pair().copy(streak = 3)), "2026-11-11T18:00") { completePairPart("p1") }
        s = run(s, "2026-11-12T00:06") // the day closes first, with whatever that costs
        val gold = s.player.gold
        s = run(s, "2026-11-12T08:40") { pairRead("p1", "rui", "Rui", emptyMap(), gone = false, partnerPause = "2026-11-11/2026-11-18") }
        assertEquals(PairOutcome.UNKNOWN, s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertEquals(gold, s.player.gold)
        assertEquals(3, s.p().streak)
        assertTrue(ToastKind.PAIR_PAUSED_PARTNER in toasts(s))
        assertFalse(pauseCovers("2026-11-11/2026-11-18", "2026-11-19"))
    }

    @Test fun `a cycle missed during my own pause costs nothing and keeps the pair's sequence`() {
        var s = withPair(pair().copy(streak = 3))
        s = run(s, "2026-11-11T09:30") { startPause(3) }
        assertEquals("2026-11-11/2026-11-13", s.pauseToShare("2026-11-11"))
        assertEquals(listOf("p1"), s.pairsOwedPause("2026-11-11").map { it.id })
        val xp = s.player.xp
        val gold = s.player.gold
        s = run(s, "2026-11-12T00:06") { pairPauseSent("p1", "2026-11-11/2026-11-13") }
        assertEquals(PairOutcome.MISSED, s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertEquals(xp, s.player.xp)
        assertEquals(gold, s.player.gold)
        assertEquals(3, s.p().streak)
        assertTrue(ToastKind.PAIR_PAUSED_SELF in toasts(s))
        assertTrue(s.pairsOwedPause("2026-11-12").isEmpty())
    }

    @Test fun `a backup put over the game keeps the pairs this phone is in`() {
        val live = withPair(pair().copy(streak = 5))
        val backup = GameState(onboarded = true, plus = true, pairs = listOf(pair().copy(streak = 1), pair().copy(id = "old")))
        val merged = backup.keepingLive(live, at("2026-11-11T10:00"))
        assertEquals(listOf("p1", "old"), merged.pairs.map { it.id })
        assertEquals(5, merged.pairs.first().streak)
        assertFalse(merged.plus)
    }

    /** A backup from the evening of the 11th, sequence at 5, put on a new phone on the morning of [day]. */
    private fun restored(day: String, doneBefore: Boolean = false): GameState {
        var backup = withPair(pair().copy(streak = 5))
        if (doneBefore) backup = run(backup, "2026-11-11T18:00") { completePairPart("p1"); pairSent("p1", "2026-11-11") }
        return run(backup.keepingLive(GameState(), at("${day}T09:00")), "${day}T09:00")
    }
    private fun GameState.back(time: String, mine: Map<String, PartnerMark>?, theirs: Map<String, PartnerMark>, uid: String = "ana2") =
        run(run(this, time) { pairReclaimed("p1", uid, mine) }, time) { pairRead("p1", "rui", "Rui", theirs, gone = false) }

    @Test fun `a backup from before yesterday's mission waits for the cloud, and keeps the sequence`() {
        val s = restored("2026-11-12")
        assertNull(s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        val back = s.back("2026-11-12T09:01", mapOf("2026-11-11" to mark("2026-11-11T22:00")), mapOf("2026-11-11" to mark("2026-11-11T21:00")))
        val part = back.p().parts.first { it.cycle == "2026-11-11" }
        assertEquals(PairOutcome.BOTH, part.outcome)
        assertTrue(part.xpGained > 0)
        assertFalse(part.sent) // told again, for a partner who hadn't read it
        assertEquals(6, back.p().streak)
        assertEquals("ana2", back.p().myUid)
        assertEquals(0L, back.p().restoredAt)
        assertFalse(ToastKind.PAIR_MISSED in toasts(back))
    }

    @Test fun `a backup from after yesterday's mission sends it again and counts it once`() {
        val s = restored("2026-11-12", doneBefore = true)
        val marks = mapOf("2026-11-11" to mark("2026-11-11T18:00"))
        val reclaimed = run(s, "2026-11-12T09:01") { pairReclaimed("p1", "ana2", marks) }
        assertFalse(reclaimed.p().parts.first { it.cycle == "2026-11-11" }.sent)
        assertEquals(s.player.xp, reclaimed.player.xp)
        assertEquals(6, s.back("2026-11-12T09:01", marks, marks).p().streak)
    }

    @Test fun `today's mission done before the reinstall is done again without the player`() {
        val today = mapOf("2026-11-12" to mark("2026-11-12T08:00"))
        val back = restored("2026-11-12", doneBefore = true).back("2026-11-12T09:01", today, emptyMap())
        val part = back.p().parts.first { it.cycle == "2026-11-12" }
        assertEquals(at("2026-11-12T08:00"), part.doneAt)
        assertEquals(QuestStatus.DONE, part.quest?.status)
        assertFalse(part.sent)
        // Under the same id the cloud already has it, and would refuse it twice.
        assertTrue(restored("2026-11-12").back("2026-11-12T09:01", today, emptyMap(), uid = "ana").p().parts.first { it.cycle == "2026-11-12" }.sent)
    }

    @Test fun `cycles the backup never saw count as they went`() {
        val days = listOf("2026-11-11", "2026-11-12", "2026-11-13")
        val all = days.associateWith { mark("${it}T20:00") }
        assertEquals(8, restored("2026-11-14").back("2026-11-14T09:01", all, all).p().streak)
        // The 12th really was missed: on hold there, and back with the 13th, as on the partner's phone.
        val s = restored("2026-11-14").back("2026-11-14T09:01", all - "2026-11-12", all)
        assertTrue(ToastKind.PAIR_MISSED in toasts(s))
        assertEquals(7, s.p().streak)
        assertEquals("2026-11-13", s.p().recoveredOn)
    }

    @Test fun `without an answer from the cloud a restored pair settles in the end`() {
        val s = restored("2026-11-12")
        assertNull(run(s, "2026-11-13T20:00").p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertTrue(ToastKind.PAIR_MISSED in toasts(run(s, "2026-11-13T21:01")))
        // The old part couldn't be read: what the backup has is all there is.
        assertEquals(0, s.back("2026-11-12T09:01", null, emptyMap()).p().streak)
    }

    @Test fun `days kept offline after a restore are not judged again when the cloud answers`() {
        var s = restored("2026-11-12", doneBefore = true)
        for (d in 12..15) { s = run(s, "2026-11-${d}T10:00") { completePairPart("p1") }; s = run(s, "2026-11-${d}T22:00") }
        assertEquals(0L, s.p().restoredAt) // it gave up waiting
        val mine = mapOf("2026-11-11" to mark("2026-11-11T18:00"))
        val back = s.back("2026-11-15T23:00", mine, (11..15).associate { "2026-11-$it" to mark("2026-11-${it}T20:00") })
        assertFalse(ToastKind.PAIR_MISSED in toasts(back))
        assertEquals(PairOutcome.BOTH, back.p().parts.first { it.cycle == "2026-11-14" }.outcome)
        assertTrue(back.p().streak >= 6)
        // Answered within the wait, but days later than the restore: only what came before it is filled in.
        var soon = restored("2026-11-12", doneBefore = true)
        soon = run(soon, "2026-11-12T10:00") { completePairPart("p1") }
        soon = soon.back("2026-11-13T09:00", mine, mapOf("2026-11-11" to mark("2026-11-11T20:00"), "2026-11-12" to mark("2026-11-12T20:00")))
        assertEquals(7, soon.p().streak)
    }

    @Test fun `under the same id, what the cloud has is not sent again nor its gaps held against the player`() {
        var s = run(withPair(pair().copy(streak = 5)), "2026-11-11T18:00") { completePairPart("p1") }
        s = Engine.run(s, Ctx(content, at("2026-11-14T09:00"), zone, Random(1)), before = { markPairsRestored() })
        val back = run(s, "2026-11-14T09:01") { pairReclaimed("p1", "ana", mapOf("2026-11-11" to mark("2026-11-11T18:00"))) }
        assertTrue(back.p().parts.first { it.cycle == "2026-11-11" }.sent)
        assertEquals(listOf("2026-11-11", "2026-11-14"), back.p().parts.map { it.cycle })
    }

    @Test fun `a restored one-off waits for the cloud before it ends`() {
        val p = pair(PairRepeat.ONCE, start = "2026-11-12")
        val backup = withPair(p)
        val s = run(backup.keepingLive(GameState(), at("2026-11-13T09:00")), "2026-11-13T09:00")
        assertFalse(s.p().ended)
        val both = mapOf("2026-11-12" to mark("2026-11-12T20:00"))
        val back = s.back("2026-11-13T09:01", both, both)
        assertEquals(PairOutcome.BOTH, back.p().parts.single().outcome)
        assertTrue(back.p().ended)
        assertTrue(back.player.xp > s.player.xp || back.player.level > s.player.level)
    }

    @Test fun `a save restored by Android marks its pairs once, a live one is left alone`() {
        val backup = withPair(pair().copy(streak = 5))
        val s = Engine.run(backup, Ctx(content, at("2026-11-12T09:00"), zone, Random(1)), before = { markPairsRestored() })
        assertEquals("2026-11-11", s.p().restoredFrom)
        assertNull(s.p().parts.first { it.cycle == "2026-11-11" }.outcome)
        assertEquals(PairOutcome.MISSED, run(backup, "2026-11-12T09:00").p().parts.first { it.cycle == "2026-11-11" }.outcome)
    }

    @Test fun `an each-their-own pair mission swaps once a cycle, a shared one never`() {
        var s = withPair(pair().copy(defId = PairRules.EACH))
        val q = s.pairQuests().single()
        assertTrue(s.canSwapPair(q.id, at("2026-11-11T09:01")))
        s = run(s, "2026-11-11T09:01") { swapPairQuest(q.id) }
        val swapped = s.pairQuests().single()
        assertEquals(q.id, swapped.id)
        assertNotEquals(q.defId, swapped.defId)
        assertFalse(s.canSwapPair(q.id, at("2026-11-11T09:02")))
        assertEquals(swapped, run(s, "2026-11-11T09:02") { swapPairQuest(q.id) }.pairQuests().single())
        val shared = withPair(pair().copy(defId = PairRules.RANDOM))
        assertFalse(shared.canSwapPair(shared.pairQuests().single().id, at("2026-11-11T09:01")))
    }

    @Test fun `pairs started in a day have a ceiling, higher with CoreQuest+`() {
        var s = GameState(onboarded = true)
        repeat(3) { i -> s = run(s, "2026-11-11T09:00") { addPair(pair().copy(id = "p$i")); leavePair("p$i") } }
        assertEquals(0, s.newPairsLeft("2026-11-11"))
        assertEquals(2, s.copy(plus = true).newPairsLeft("2026-11-11"))
        assertEquals(3, s.newPairsLeft("2026-11-12"))
    }
}
