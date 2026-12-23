package com.lifup.app.domain

import java.time.LocalDate
import java.time.temporal.ChronoUnit

// ── Time away ─────────────────────────────────────────────────────────────────
//
// Someone who stops opening the app isn't failing missions, they're gone. The first days cost what a failed day
// costs; after that nothing more is lost, the notifications go quiet, and coming back meets one card instead of
// a report per day. A pause is an announced absence, so its days don't count.

/** Days since the player last used the app; 0 while that isn't known (saves from before it was recorded). */
fun GameState.daysAway(today: LocalDate): Int =
    lastSeen?.let { ChronoUnit.DAYS.between(LocalDate.parse(it), today).toInt().coerceAtLeast(0) } ?: 0

/** Past the days that cost something: no more losses, portals or nudges until the player is back. */
fun GameState.isAway(today: LocalDate) = daysAway(today) > Rules.AWAY_LOSS_DAYS

/** The few messages someone away gets, by days gone. After [LAST] the app stays silent. */
enum class Comeback(val day: Int) { DOOR_OPEN(3), WEEK(7), FORTNIGHT(14), LAST(30) }

fun GameState.comebackToday(today: LocalDate): Comeback? = daysAway(today).let { d -> Comeback.entries.firstOrNull { it.day == d } }

/** Starts counting for a save that never recorded a visit, without taking this moment for one. */
fun Tx.startSeen() {
    if (s.lastSeen == null) s = s.copy(lastSeen = ctx.todayKey)
}

/** The player is here: the app is open, or they acted from a notification or a widget. */
fun Tx.markSeen() {
    if (s.onboarded && s.isAway(ctx.today)) welcomeBack()
    if (s.lastSeen != ctx.todayKey) s = s.copy(lastSeen = ctx.todayKey)
}

/** Folds what piled up while away into one card, shown first; brief notices go straight to the history. */
private fun Tx.welcomeBack() {
    val since = s.lastSeen ?: return
    val days = s.daysAway(ctx.today) - 1
    val reports = s.rewards.filterIsInstance<Reward.DayReport>().filter { it.day >= since }
    s.rewards.filterIsInstance<Reward.Toast>().forEach { dismissReward(it.id) }
    val left = s.rewards.filterNot { r ->
        r is Reward.WelcomeBack || r in reports ||
            (r is Reward.WeekReport && LocalDate.parse(r.weekStart).plusDays(6).toString() >= since) ||
            (r is Reward.BossSecondChallenge && r.bossId != s.boss?.bossId)
    }
    s = s.copy(rewards = emptyList())
    reward { Reward.WelcomeBack(it, days, reports.sumOf { r -> r.penalty?.xpLost ?: 0 }, reports.sumOf { r -> r.penalty?.goldLost ?: 0 }, s.player.bestStreak) }
    s = s.copy(rewards = s.rewards + left)
}
