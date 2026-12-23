package com.lifup.app.domain

import com.lifup.app.system.Alarms
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.ZoneId
import kotlin.random.Random

/** Days without opening the app: the first two cost, the rest don't, and coming back is one card. */
class AwayTest {
    private val zone = ZoneId.of("Europe/Lisbon")
    private val content = Content.load { File("src/main/assets/content/$it").readText() }
    private val start = LocalDate.parse("2026-10-14")

    private fun ctx(time: String) = Ctx(content, LocalDateTime.parse(time).atZone(zone).toInstant().toEpochMilli(), zone, Random(1))
    private fun run(state: GameState, time: String, action: Tx.() -> Unit = {}) = Engine.run(state, ctx(time), action = action)

    /** A level 20 player with a streak and nothing left to announce, last seen on [start]. */
    private fun player(): GameState = run(GameState(onboarded = true, unlockAll = true), "${start}T09:00") { markSeen() }
        .let { it.copy(player = it.player.copy(level = 20, streak = 10, bestStreak = 12), rewards = emptyList()) }

    /** The midnight alarm closing each day on its own, [days] times. */
    private fun GameState.leftAlone(days: Int): GameState = (1..days).fold(this) { s, d -> run(s, "${start.plusDays(d.toLong())}T00:01") { rollPortal() } }

    @Test fun `nothing more is lost after two days away`() {
        val three = player().leftAlone(3) // the last day played and two away
        val week = player().leftAlone(7)
        val threeWeeks = player().leftAlone(21)
        assertTrue(three.player.xp < 0)
        // Avoid missions still pay on their own, so an absent day may add but never take.
        assertTrue(week.player.gold >= three.player.gold && week.player.xp >= three.player.xp)
        assertTrue(threeWeeks.player.gold >= week.player.gold && threeWeeks.player.xp >= week.player.xp)
        assertEquals(three.count(StatKey.PENALTIES_TAKEN), threeWeeks.count(StatKey.PENALTIES_TAKEN))
        assertEquals(0, threeWeeks.player.streak)
        assertEquals(12, threeWeeks.player.bestStreak)
        assertFalse(threeWeeks.penalty.active)
    }

    @Test fun `coming back after 7 or 21 days shows one card first and no failed days`() {
        for (days in listOf(7, 21)) {
            val gone = player().leftAlone(days)
            val lost = gone.rewards.filterIsInstance<Reward.DayReport>().sumOf { it.penalty?.goldLost ?: 0 }
            val back = run(gone, "${start.plusDays(days.toLong())}T10:00") { markSeen() }
            val card = back.rewards.first() as Reward.WelcomeBack
            assertEquals(days - 1, card.days)
            assertEquals(lost, card.goldLost)
            assertTrue(back.rewards.none { it is Reward.DayReport || it is Reward.WeekReport || it is Reward.Toast })
            assertEquals(1, back.rewards.count { it is Reward.WelcomeBack })
            assertEquals(back.day, back.lastSeen)
            // Seen again the same day: no second card.
            assertEquals(1, run(back, "${back.day}T12:00") { markSeen() }.rewards.count { it is Reward.WelcomeBack })
        }
    }

    @Test fun `with the phone off the whole time it is still one card`() {
        val back = run(player(), "${start.plusDays(10)}T10:00") { markSeen() }
        assertTrue(back.rewards.first() is Reward.WelcomeBack)
        assertTrue(back.rewards.none { it is Reward.DayReport })
        assertEquals(0, back.player.streak)
    }

    @Test fun `a day or two missed keeps the usual reports`() {
        val back = run(player().leftAlone(2), "${start.plusDays(2)}T10:00") { markSeen() }
        assertTrue(back.rewards.none { it is Reward.WelcomeBack })
        assertEquals(2, back.rewards.count { it is Reward.DayReport })
    }

    @Test fun `a pause is not time away`() {
        val paused = run(player(), "${start}T09:30") { startPause(7) }.leftAlone(7)
        assertFalse(paused.isAway(start.plusDays(7)))
        val back = run(paused, "${start.plusDays(7)}T10:00") { markSeen() }
        assertTrue(back.rewards.none { it is Reward.WelcomeBack })
        assertEquals(10, back.player.streak)
    }

    @Test fun `a save that never recorded a visit is not away`() {
        assertEquals(0, player().copy(lastSeen = null).daysAway(start.plusDays(30)))
        assertEquals(start.toString(), run(player().copy(lastSeen = null), "${start}T11:00") { startSeen() }.lastSeen)
    }

    @Test fun `away means a few words further and further apart, then silence, and no portals`() {
        val s = player()
        val days = (1..60).filter { s.comebackToday(start.plusDays(it.toLong())) != null }
        assertEquals(listOf(3, 7, 14, 30), days)
        assertNull(s.comebackToday(start.plusDays(31)))
        // Every hour of a day away: no portal opens, whatever the dice say.
        val gone = s.leftAlone(5)
        val after = (8..21).fold(gone) { g, h -> Engine.run(g, ctx("${start.plusDays(5)}T%02d:00".format(h)).let { Ctx(content, it.now, zone, Random(h)) }, action = { rollPortal() }) }
        assertNull(after.portal)
        // Nothing to say on day 5: the phone sleeps until midnight.
        val wake = Alarms.nextWake(gone, ctx("${start.plusDays(5)}T10:00"), reminderDone = false)
        assertEquals(ctx("${start.plusDays(5)}T10:00").nextMidnight() + 2_000, wake)
    }
}
