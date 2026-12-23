package com.lifup.app.domain

import java.time.LocalDate
import java.time.temporal.ChronoUnit
import kotlin.math.floor
import kotlin.math.roundToInt

/**
 * Brings the state up to date with the clock: closes the previous day (rewards, streak, penalty),
 * opens today, rotates the weekly boss/shop and expires timed things. Safe to call any number of times.
 */
fun Tx.ensureDay() {
    if (s.seed == 0L) s = s.copy(seed = ctx.rng.nextLong().takeIf { it != 0L } ?: 1L)
    if (s.day.isEmpty()) {
        s = s.copy(day = ctx.todayKey, daily = DailyFlags(ctx.todayKey), statsWeek = ctx.weekKey)
        syncWeekly()
        s = s.copy(quests = generateDailyQuests(s, content, ctx.today))
    } else if (LocalDate.parse(s.day) < ctx.today) {
        // Only move forward: a clock set back (manual change, timezone hop) never re-closes a day.
        val last = LocalDate.parse(s.day)
        splitFocusAtDayEnd(last)
        closeDay(last)
        s.settings.rigorNext?.let { r -> s = s.copy(settings = s.settings.copy(rigor = r, rigorNext = null)) }
        rollWeek()
        syncWeekly()
        // The day before's missions, swapped-away ones too, come up less today; after a gap they're forgotten.
        s = s.copy(recentDefIds = if (last == ctx.today.minusDays(1)) (s.quests.map { it.defId } + s.daily.swappedOut).toSet() else emptySet())
        s = s.copy(
            day = ctx.todayKey,
            daily = DailyFlags(ctx.todayKey),
            quests = generateDailyQuests(s, content, ctx.today),
            sideQuests = s.sideQuests.filterNot { it.done },
            timers = emptyMap(),
            snoozes = emptyMap(),
            todayReminders = emptyMap(),
            run = null,
        )
    }
    rollMonth()
    enterPausedDay()
    s = s.copy(buffs = s.buffs.filter { it.expiresAt > ctx.now })
    expirePenalty()
    settleFocus()
    ensureBoss()
    ensureSecondChallenge()
    ensureShop()
    expirePortal()
    ensurePairs()
}

/**
 * A focus session for one of the day's missions that is still running when the day closes (or ended unseen): the
 * minutes before the day's end go to that mission, which is about to be judged, and the session carries on without
 * one. Today's missions reuse their definitions' ids, so otherwise the minutes would land on today's namesake.
 */
private fun Tx.splitFocusAtDayEnd(day: LocalDate) {
    val f = s.focus ?: return
    val questId = f.questId?.takeIf { id -> s.quests.any { it.id == id } } ?: return
    val end = ctx.dayStart(day.plusDays(1))
    if (f.startedAt >= end) return
    s = s.copy(focus = f.copy(questId = null))
    // Statistics and XP come when the session ends, for all its minutes.
    creditFocus(f.creditableMinutes(minOf(end, ctx.now)), questId, pomodoro = f.pomodoro != null, counted = 0.0)
}

private fun Tx.closeDay(day: LocalDate) {
    val daily = s.countedQuests()
    val rest = s.daily.rest
    // A side quest counts once, on the night of the day it was written for; after that it's a plain to-do,
    // so one forgotten task can't fail every day that follows.
    val sideFailed = s.sidePending(day.toString())
    val done = daily.count { it.isSuccessful() }
    // Unfinished penalty missions don't feed the next penalty.
    val failed = daily.size - done + sideFailed
    val total = daily.size + sideFailed
    val ratio = if (total == 0) 1.0 else done.toDouble() / total
    val perfect = daily.isNotEmpty() && failed == 0
    val passed = ratio >= Rules.passRatio(s.settings.rigor)
    val hadPenaltyBefore = s.dayLog.lastOrNull()?.penalty == true

    // Avoid/limit quests kept until midnight pay out now.
    var bonusXp = 0
    if (!rest) {
        val passives = s.passives(content, ctx.now)
        daily.filter { it.status == QuestStatus.OPEN && it.isSuccessful() }.forEach { q ->
            bonusXp += gainXp(q.xp, q.family(), extra = passives.missionXpBonus(s, q, ctx.hour))
            gainGold(q.gold, extra = passives.missionGoldBonus(s, q))
            gainAttributes(groupOf(q))
            count(StatKey.QUESTS_COMPLETED)
            val rec = s.records[q.defId] ?: QuestRecord()
            s = s.copy(records = s.records + (q.defId to rec.copy(count = rec.count + 1)))
            tallyWeekly(q, +1)
        }
    }

    if (!rest) recordMissions(daily, day)
    count(StatKey.STEPS, s.daily.steps.toLong())

    // A penalty lasts 24 hours: its missions only lift it early, and leftovers just expire.
    expirePenalty()

    var penaltyInfo: PenaltyInfo? = null
    var streakSavedBy: String? = null
    var restored = false
    val recovery = s.recovery
    // Days skipped entirely (device off, app never ran) break the streak for good, unless they were paused.
    val gap = ChronoUnit.DAYS.between(day, ctx.today)
    val gapPaused = gap > 1 && (1 until gap).all { s.pausedOn(day.plusDays(it).toString()) }
    val skipped = gap > 1 && !gapPaused
    // A rest day (or a pause) neither uses nor loses the chance to win the streak back: it moves to the next day.
    s = s.copy(recovery = recovery?.takeIf { rest && !skipped && it.day == day.toString() }?.copy(day = ctx.todayKey))
    when {
        rest -> Unit
        passed -> {
            if (perfect) {
                val dailyBonus = s.passives(content, ctx.now).dailyBonus.roundToInt()
                val bonus = gainXp(dailyBonus, boosted = false)
                bonusXp += bonus
                squadAdded(SquadGain(xp = bonus))
                count(StatKey.PERFECT_DAYS)
                if (hadPenaltyBefore) count(StatKey.COMEBACKS)
            }
            restored = perfect && recovery?.day == day.toString()
            if (restored) s = s.copy(recoveryWeek = weekOf(day))
            setStreak((if (restored) recovery!!.streak else s.player.streak) + 1)
        }
        // Gone for days: the streak ends, but nobody is there to be charged for more missions.
        s.isAway(day) -> { setStreak(0); s = s.copy(recovery = null) }
        else -> {
            val result = applyFailure(daily, failed, total, ratio, weekOf(day), skipped)
            penaltyInfo = result.first
            streakSavedBy = result.second
        }
    }

    if (gapPaused) markPausedGap(day.plusDays(1), ctx.today.minusDays(1))
    val away = s.isAway(day)
    // Paused days were announced: the time away starts counting after them.
    if (s.lastSeen != null && (s.daily.paused || gapPaused)) s = s.copy(lastSeen = maxOf(s.lastSeen!!, (if (gapPaused) ctx.today.minusDays(1) else day).toString()))
    // An echo that absorbs the penalty saves the load as it saves the streak.
    updateLoad(
        (passed || penaltyInfo?.absorbedBy != null) && !rest, perfect && !rest, rest, skipped = skipped,
        restored = restored, held = streakSavedBy != null && penaltyInfo?.absorbedBy == null,
    )
    if (skipped && s.player.streak > 0) setStreak(0)
    if (skipped) s = s.copy(recovery = null)

    s = s.copy(dayLog = (s.dayLog + DayLog(day.toString(), done, daily.size, perfect && !rest, penaltyInfo != null && penaltyInfo.absorbedBy == null && !penaltyInfo.grace, rest, passed && !rest, sideFailed)).takeLast(Rules.DAY_LOG_DAYS))
    // A paused day has nothing to report; a week away shouldn't come back as seven cards.
    if (!s.daily.paused && !away) reward { Reward.DayReport(it, day.toString(), done, daily.size, perfect && !rest, rest, s.player.streak, bonusXp, penaltyInfo, streakSavedBy, passed && !rest, restored, sideFailed) }
    // The perfect day's echo comes once the day is closed: avoid and limit missions can still break until midnight.
    if (perfect && !rest) rollExtraction()
}

private fun Tx.setStreak(value: Int) {
    val old = s.player.streak
    s = s.copy(player = s.player.copy(streak = value, bestStreak = maxOf(s.player.bestStreak, value)))
    if (value > old) Rules.STREAK_MILESTONES.firstOrNull { it.days == value }?.let { m ->
        if (m.gold > 0) gainGold(m.gold, boosted = false)
        m.items.forEach { addItem(it) }
        reward { Reward.StreakMilestone(it, m.days, m.gold, m.items) }
        m.shadowId?.let { gainShadow(it, SourceType.STREAK, EchoOrigin.STREAK, m.days.toString()) }
    }
}

/** Returns the penalty summary and, if the streak survived, what saved it. Immunity spares the losses, not the streak. */
private fun Tx.applyFailure(daily: List<Quest>, failed: Int, total: Int, ratio: Double, week: String, skipped: Boolean): Pair<PenaltyInfo, String?> {
    // Still learning: the day counts as failed (no streak) but costs nothing, and no immunity or weekly save is spent on it.
    if (s.inGrace()) return PenaltyInfo(failed, total, 0, 0, 0, grace = true) to null
    val info = tryCooldownPassive(Passive.PENALTY_IMMUNITY)?.let { shadow ->
        toast(ToastKind.PASSIVE_FIRED, shadow.id)
        squadAdded(SquadGain(saves = 1))
        PenaltyInfo(failed, total, 0, 0, 0, absorbedBy = shadow.id)
    } ?: penalize(daily, failed, total, ratio)
    // Skipped days after this one break the streak whatever happens: no shield or echo is spent on it.
    return info to (if (skipped) null else saveStreak(week))
}

/** The ISO week a day belongs to: a Sunday closed after midnight still counts for its own week. */
private fun weekOf(day: LocalDate) = day.with(java.time.temporal.TemporalAdjusters.previousOrSame(java.time.DayOfWeek.MONDAY)).toString()

/**
 * What a failed day costs: the undone share of what its missions would have paid, times the difficulty,
 * fading over a run of failed days (a week away costs a few days, not seven). Penalty missions only come
 * on the first failed day of a run, so the app block or the halved rewards never last the whole run.
 */
private fun Tx.penalize(daily: List<Quest>, failed: Int, total: Int, ratio: Double): PenaltyInfo {
    val rigor = s.settings.rigor
    count(StatKey.PENALTIES_TAKEN)
    val run = s.dayLog.takeLastWhile { !it.passed && !it.rest }.size
    val share = Rules.lossMultiplier(rigor) * (1 - ratio) * Rules.failRunFactor(run)
    val reduce = s.passives(content, ctx.now).penaltyReduce
    val fullXp = daily.sumOf { it.xp } * share
    val fullGold = daily.sumOf { it.gold } * share
    val xpLost = floor(fullXp * (1 - reduce)).toInt()
    val goldBase = floor(fullGold * (1 - reduce)).toInt()
    squadAdded(SquadGain(xp = floor(fullXp).toInt() - xpLost, gold = floor(fullGold).toInt() - goldBase))
    val goldLost = loseGold(goldBase)
    loseXp(xpLost)

    val severe = ratio < Rules.severeRatio(rigor) && run == 0
    val questCount = if (severe) Rules.penaltyMissionCount(rigor, ratio) else 0
    val quests = content.penaltyQuests.shuffled(ctx.rng).take(questCount).mapIndexed { i, def ->
        buildQuest(def, 1, QuestOrigin.PENALTY, "${def.id}_${s.nextId}_$i")
    }
    if (severe) {
        s = s.copy(penalty = Penalty(active = true, quests = quests, blockStart = ctx.now, blockEnd = ctx.now + Rules.PENALTY_MS, xpLost = xpLost, goldLost = goldLost), nextId = s.nextId + 1)
    }

    return PenaltyInfo(failed, total, xpLost, goldLost, quests.size)
}

/**
 * A failed day breaks the streak unless a guarding echo or the shield saves it. Only one save a week,
 * the comeback included (a perfect day right after), so protections can't stack into skipping half the week.
 */
private fun Tx.saveStreak(week: String): String? {
    val streak = s.player.streak
    if (streak <= 0) return null
    val spare = s.recoveryWeek != week
    val saved = if (!spare) null else tryCooldownPassive(Passive.STREAK_PROTECT)?.let { shadow ->
        toast(ToastKind.PASSIVE_FIRED, shadow.id)
        squadAdded(SquadGain(saves = 1))
        shadow.id
    } ?: "escudo_constancia".takeIf { s.items(it) > 0 }?.also { addItem(it, -1); count(StatKey.ITEMS_USED) }
    if (saved != null) {
        s = s.copy(recoveryWeek = week)
        return saved
    }
    setStreak(0)
    if (spare) s = s.copy(recovery = StreakRecovery(streak, ctx.todayKey))
    return null
}

/** Ends a penalty once its 24 hours are over. */
fun Tx.expirePenalty() {
    if (s.penalty.active && s.penalty.blockEnd <= ctx.now) s = s.copy(penalty = Penalty())
}

/**
 * Whether a penalty blocks the distracting apps: the player wants it, picked some and the phone can tell
 * which app is open. Otherwise the penalty halves mission rewards instead ([penaltyCut]).
 */
fun GameState.penaltyBlocks() = settings.blockOnPenalty && settings.blockedApps.isNotEmpty() && screenMeasurable && overlayAllowed

/**
 * While apps are being held (a penalty that blocks, or a no-quitting focus session with blocking), the block can't be
 * switched off and no app can be taken off the list: the ways out are the penalty's missions, its item, or finishing.
 */
fun GameState.blockLocked(now: Long) =
    (penalty.active && penalty.blockEnd > now && penaltyBlocks()) || focus?.let { it.strict && it.blockApps && it.endsAt() > now } == true

fun Tx.setBlockOnPenalty(on: Boolean) {
    if (!on && s.blockLocked(ctx.now)) return
    updateSettings { it.copy(blockOnPenalty = on) }
}

fun Tx.setBlockedApps(apps: List<String>) {
    val kept = if (s.blockLocked(ctx.now)) s.settings.blockedApps.filterNot { it in apps } else emptyList()
    updateSettings { it.copy(blockedApps = apps + kept) }
}

fun Tx.clearPenalty(cleared: Boolean) {
    if (!s.penalty.active) return
    val lost = s.penalty
    s = s.copy(penalty = Penalty())
    if (cleared) {
        count(StatKey.PENALTIES_CLEARED)
        redeem(lost)
    }
    toast(ToastKind.PENALTY_CLEARED)
}

/** Redemption echoes give back their share of what the failed day cost, once its penalty missions are done. */
private fun Tx.redeem(lost: Penalty) {
    val share = s.passives(content, ctx.now).redemption
    if (share <= 0 || (lost.xpLost <= 0 && lost.goldLost <= 0)) return
    val xp = gainXp((lost.xpLost * share).roundToInt(), hitsBoss = false, boosted = false)
    val gold = gainGold((lost.goldLost * share).roundToInt(), boosted = false)
    squadAdded(SquadGain(xp = xp, gold = gold))
    val echo = s.squad.mapNotNull { content.shadowById[it] }.firstOrNull { it.passive == Passive.REDEMPTION }?.id.orEmpty()
    toast(ToastKind.REDEEMED, "$echo:$xp:$gold")
}

fun GameState.restDaysLeft(weekKey: String) =
    Rules.restDaysPerWeek(settings.rigor) - (if (restWeek == weekKey) restUsed else 0)

/** Rest can be called before noon while the week's allowance lasts; undoing it gives the day back. */
fun GameState.canRest(ctx: Ctx) = !daily.paused && (daily.rest || (ctx.hour < Rules.REST_DEADLINE_HOUR && restDaysLeft(ctx.weekKey) > 0))

fun Tx.toggleRestDay() {
    if (s.daily.paused) return
    if (s.daily.rest) {
        s = s.copy(daily = s.daily.copy(rest = false), restUsed = if (s.restWeek == ctx.weekKey) (s.restUsed - 1).coerceAtLeast(0) else s.restUsed)
        return
    }
    if (!s.canRest(ctx)) return
    val used = if (s.restWeek == ctx.weekKey) s.restUsed else 0
    s = s.copy(daily = s.daily.copy(rest = true), restWeek = ctx.weekKey, restUsed = used + 1)
}

/** True while the penalty window says distracting apps must be blocked. */
fun GameState.penaltyBlockActive(now: Long) =
    penalty.active && settings.blockOnPenalty && penalty.blockEnd > now && penalty.blockStart <= now
