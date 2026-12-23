package com.lifup.app.system

import android.Manifest
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import com.lifup.app.AppActivity
import com.lifup.app.R
import com.lifup.app.domain.Comeback
import com.lifup.app.domain.Rules
import com.lifup.app.domain.text

object Notifications {
    /** Focus sessions and runs: silent, but shown on the lock screen like a clock timer. */
    const val CH_LIVE = "live"
    const val CH_EVENTS = "events"
    const val CH_REMINDERS = "reminders"

    const val ID_SESSION = 1337
    const val ID_GPS = 1338
    private const val ID_RUN = 1339
    const val ID_PORTAL = 2001
    private const val ID_FOCUS_DONE = 2002
    const val ID_PENALTY = 2003
    const val ID_BEDTIME = 2006
    const val ID_REMINDER = 2004
    const val ID_POMODORO = 2005
    private const val ID_TIMER = 1340
    const val ID_BOSS = 2007
    const val ID_BOSS2 = 2008
    const val ID_COMEBACK = 2009
    const val ID_LIMIT = 2010
    const val ID_AVOID = 2020
    private const val ID_REMIND = 3000
    private const val ID_PAIR = 4000

    /** One notification per reminded mission or side quest, steady across days. */
    fun remindId(itemId: String) = ID_REMIND + (itemId.hashCode() and 0x3FF)

    /**
     * Something running right now (a focus session, a run): public on the lock screen and, on Android 16+,
     * a Live Update with its own chip in the status bar, like the clock's timer.
     */
    fun NotificationCompat.Builder.live(category: String): NotificationCompat.Builder =
        setVisibility(NotificationCompat.VISIBILITY_PUBLIC).setCategory(category).setRequestPromotedOngoing(true)

    fun createChannels(context: Context) {
        val nm = context.getSystemService(NotificationManager::class.java)
        // Channels of earlier versions, now unused: removed so they don't linger in the system settings.
        listOf("session", "session_quiet").forEach(nm::deleteNotificationChannel)
        nm.createNotificationChannels(
            listOf(
                NotificationChannel(CH_LIVE, context.getString(R.string.channel_live), NotificationManager.IMPORTANCE_DEFAULT).apply {
                    setSound(null, null); enableVibration(false); setShowBadge(false); lockscreenVisibility = android.app.Notification.VISIBILITY_PUBLIC
                },
                NotificationChannel(CH_EVENTS, context.getString(R.string.channel_events), NotificationManager.IMPORTANCE_HIGH),
                NotificationChannel(CH_REMINDERS, context.getString(R.string.channel_reminders), NotificationManager.IMPORTANCE_DEFAULT),
            )
        )
    }

    fun openApp(context: Context, route: String = "today"): PendingIntent = PendingIntent.getActivity(
        context, route.hashCode(),
        Intent(Intent.ACTION_VIEW, Uri.parse("lifup://$route"), context, AppActivity::class.java)
            .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP),
        PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
    )

    private fun canPost(context: Context) =
        ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) == PackageManager.PERMISSION_GRANTED

    /** [timeoutMs]: gone by itself once it stops being true (a portal closing, a Pomodoro phase ending). */
    private fun post(
        context: Context, id: Int, channel: String, title: String, text: String, route: String,
        timeoutMs: Long? = null, action: NotificationCompat.Action? = null,
    ) {
        if (!canPost(context)) return
        val b = NotificationCompat.Builder(context, channel)
            .setSmallIcon(R.drawable.ic_stat_lifup)
            .setContentTitle(title)
            .setContentText(text)
            .setStyle(NotificationCompat.BigTextStyle().bigText(text))
            .setAutoCancel(true)
            .setContentIntent(openApp(context, route))
        timeoutMs?.let { b.setTimeoutAfter(it) }
        action?.let { b.addAction(it) }
        runCatching { NotificationManagerCompat.from(context).notify(id, b.build()) }
    }

    fun cancel(context: Context, ids: Collection<Int>) {
        val nm = NotificationManagerCompat.from(context)
        ids.forEach { runCatching { nm.cancel(it) } }
    }

    /** Counts down to the portal closing by itself (a chronometer), and goes away when it closes. */
    fun portalOpened(context: Context, quest: String, expiresAt: Long) {
        if (!canPost(context)) return
        val text = context.getString(R.string.notif_portal_text, quest)
        val n = NotificationCompat.Builder(context, CH_EVENTS)
            .setSmallIcon(R.drawable.ic_stat_lifup)
            .setContentTitle(context.getString(R.string.notif_portal_title))
            .setContentText(text)
            .setStyle(NotificationCompat.BigTextStyle().bigText(text))
            .setSubText(context.getString(R.string.notif_portal_closes))
            .setShowWhen(true)
            .setWhen(expiresAt)
            .setUsesChronometer(true)
            .setChronometerCountDown(true)
            .setTimeoutAfter((expiresAt - System.currentTimeMillis()).coerceAtLeast(1))
            .setAutoCancel(true)
            .setContentIntent(openApp(context, "today"))
            .build()
        runCatching { NotificationManagerCompat.from(context).notify(ID_PORTAL, n) }
    }

    fun focusDone(context: Context, minutes: Int) = post(
        context, ID_FOCUS_DONE, CH_EVENTS, context.getString(R.string.notif_focus_done_title),
        context.getString(R.string.notif_focus_done_text, minutes), "focus",
    )

    /** A phase change: how long this one lasts and where in the session it is; it clears when the phase ends. */
    fun pomodoroPhase(context: Context, work: Boolean, cycle: Int, rounds: Int, minutes: Int) = post(
        context, ID_POMODORO, CH_EVENTS,
        context.getString(if (work) R.string.notif_pomodoro_work else R.string.notif_pomodoro_break),
        context.getString(R.string.notif_pomodoro_text, minutes, cycle, rounds), "focus", timeoutMs = minutes * 60_000L,
    )

    fun penaltyApplied(context: Context, quests: Int) = post(
        context, ID_PENALTY, CH_EVENTS, context.getString(R.string.notif_penalty_title),
        context.getString(R.string.notif_penalty_text, quests), "today",
    )

    /** [alsoNow]: missions whose own reminder rang at the same time, named here instead of each ringing apart. */
    fun reminder(context: Context, goal: com.lifup.app.domain.DayGoal, streak: Int, alsoNow: List<String> = emptyList()) = post(
        context, ID_REMINDER, CH_REMINDERS,
        when {
            goal.safe -> context.getString(R.string.notif_reminder_safe_title)
            streak > 0 -> context.getString(R.string.notif_reminder_streak_title, streak + 1)
            else -> context.getString(R.string.notif_reminder_first_title)
        },
        (if (goal.safe) context.getString(R.string.notif_reminder_safe_text, goal.total - goal.kept)
        else (goal.needed - goal.kept).let { n ->
            context.resources.getQuantityString(if (streak > 0) R.plurals.notif_reminder_streak_text else R.plurals.notif_reminder_first_text, n, n)
        }) +
            (if (alsoNow.isEmpty()) "" else "\n" + context.getString(R.string.notif_reminder_also, alsoNow.joinToString(", "))),
        "today",
    )

    /** A word to someone away: what they keep and one small way back in. No guilt, and the last one says it is the last. */
    fun comeback(context: Context, word: Comeback, s: com.lifup.app.domain.GameState) {
        val done = s.count(com.lifup.app.domain.StatKey.QUESTS_COMPLETED).toInt()
        val level = s.player.level
        val (title, text) = when (if (word == Comeback.WEEK && done < 5) Comeback.DOOR_OPEN else word) {
            Comeback.WEEK ->
                context.getString(R.string.notif_away_week_title, done) to context.getString(R.string.notif_away_week_text)
            Comeback.DOOR_OPEN ->
                context.getString(R.string.notif_away_open_title) to context.getString(R.string.notif_away_open_text)
            Comeback.FORTNIGHT ->
                context.getString(R.string.notif_away_fortnight_title, level) to context.getString(R.string.notif_away_fortnight_text)
            Comeback.LAST ->
                context.getString(R.string.notif_away_last_title) to context.getString(R.string.notif_away_last_text, level)
        }
        post(context, ID_COMEBACK, CH_REMINDERS, title, text, "today")
    }

    /** A mission's or side quest's own reminder, with "done" ([doneAction], when one tap is enough) and "later". */
    fun personalReminder(context: Context, itemId: String, title: String, text: String, route: String, doneAction: String?) {
        if (!canPost(context)) return
        val b = NotificationCompat.Builder(context, CH_REMINDERS)
            .setSmallIcon(R.drawable.ic_stat_lifup)
            .setContentTitle(title)
            .setContentText(text)
            .setStyle(NotificationCompat.BigTextStyle().bigText(text))
            .setAutoCancel(true)
            .setContentIntent(openApp(context, route))
        doneAction?.let { b.addAction(0, context.getString(R.string.notif_remind_done), NotificationActionReceiver.intent(context, it, itemId)) }
        b.addAction(0, context.getString(R.string.notif_remind_later, Rules.SNOOZE_MIN), NotificationActionReceiver.intent(context, NotificationActionReceiver.SNOOZE, itemId))
        runCatching { NotificationManagerCompat.from(context).notify(remindId(itemId), b.build()) }
    }

    /**
     * The evening check-in for avoid missions still standing: they'll count at midnight, so a slip
     * gets marked here with one tap per mission (the notification refreshes with the ones left).
     */
    fun avoidCheck(context: Context, open: List<com.lifup.app.domain.Quest>) {
        val nm = NotificationManagerCompat.from(context)
        if (open.isEmpty()) return nm.cancel(ID_AVOID)
        if (!canPost(context)) return
        val lang = java.util.Locale.getDefault().language
        val titles = open.map { it.title.text(lang) }
        val text = context.getString(R.string.notif_avoid_text, titles.joinToString(", "))
        val b = NotificationCompat.Builder(context, CH_REMINDERS)
            .setSmallIcon(R.drawable.ic_stat_lifup)
            .setContentTitle(context.getString(R.string.notif_avoid_title))
            .setContentText(text)
            .setStyle(NotificationCompat.BigTextStyle().bigText(text))
            .setAutoCancel(true)
            .setOnlyAlertOnce(true)
            .setContentIntent(openApp(context, "today"))
        open.take(3).forEachIndexed { i, q ->
            val label = if (open.size == 1) context.getString(R.string.forbidden_fail) else context.getString(R.string.notif_avoid_fail, titles[i])
            b.addAction(0, label, NotificationActionReceiver.intent(context, NotificationActionReceiver.SLIP_AVOID, q.id))
        }
        runCatching { nm.notify(ID_AVOID, b.build()) }
    }

    /** The bedtime check-in can be confirmed straight from the notification. */
    fun bedtime(context: Context, questId: String) = post(
        context, ID_BEDTIME, CH_REMINDERS, context.getString(R.string.notif_bedtime_title),
        context.getString(R.string.notif_bedtime_text), "today",
        action = NotificationCompat.Action(0, context.getString(R.string.notif_bedtime_confirm), NotificationActionReceiver.intent(context, NotificationActionReceiver.COMPLETE, questId)),
    )

    /** Ongoing note for a step-counted run (no service: the counter runs in hardware). */
    fun run(context: Context, r: com.lifup.app.domain.RunSession?) {
        val nm = NotificationManagerCompat.from(context)
        if (r == null || !canPost(context)) { nm.cancel(ID_RUN); return }
        val now = System.currentTimeMillis()
        val n = NotificationCompat.Builder(context, CH_LIVE)
            .live(NotificationCompat.CATEGORY_WORKOUT)
            .setSmallIcon(R.drawable.ic_stat_lifup)
            .setContentTitle(context.getString(if (r.running) R.string.run_notif_running else R.string.run_notif_paused))
            .setContentText(context.getString(R.string.run_km, r.km))
            .setOngoing(true)
            .setSilent(true)
            .setShowWhen(r.running)
            .setUsesChronometer(r.running)
            .setWhen(now - r.elapsed(now))
            .setContentIntent(openApp(context, "today"))
            .build()
        runCatching { nm.notify(ID_RUN, n) }
    }

    /** Ongoing stopwatch for a mission timer started in the app, with pause and finish buttons. */
    fun missionTimer(context: Context, questId: String?, title: String, startedAt: Long, others: Int) {
        val nm = NotificationManagerCompat.from(context)
        if (questId == null || !canPost(context)) { nm.cancel(ID_TIMER); return }
        val n = NotificationCompat.Builder(context, CH_LIVE)
            .live(NotificationCompat.CATEGORY_STOPWATCH)
            .setSmallIcon(R.drawable.ic_stat_lifup)
            .setContentTitle(title)
            .setContentText(if (others > 0) context.getString(R.string.notif_timer_more, others) else context.getString(R.string.notif_timer_running))
            .setOngoing(true)
            .setSilent(true)
            .setUsesChronometer(true)
            .setWhen(startedAt)
            .setContentIntent(openApp(context, "quest/$questId"))
            .addAction(0, context.getString(R.string.a11y_pause), NotificationActionReceiver.intent(context, NotificationActionReceiver.PAUSE_TIMER, questId))
            .addAction(0, context.getString(R.string.complete), NotificationActionReceiver.intent(context, NotificationActionReceiver.COMPLETE, questId))
            .build()
        runCatching { nm.notify(ID_TIMER, n) }
    }

    /** 20:00 with a pair part still open: the partner already did theirs, or not yet. */
    fun pairNudge(context: Context, pairId: String, partner: String, mission: String, partnerDone: Boolean) = post(
        context, ID_PAIR + (pairId.hashCode() and 0x3F), CH_REMINDERS,
        context.getString(if (partnerDone) R.string.notif_pair_waiting_title else R.string.notif_pair_open_title, partner.ifBlank { "?" }),
        context.getString(R.string.notif_pair_text, mission), "today",
    )

    fun bossLastDay(context: Context, boss: String, hp: Int) = post(
        context, ID_BOSS, CH_REMINDERS, context.getString(R.string.notif_boss_title, boss),
        context.getString(R.string.notif_boss_text, hp), "boss",
    )

    fun bossSecond(context: Context, boss: String) = post(
        context, ID_BOSS2, CH_REMINDERS, context.getString(R.string.notif_boss_second_title, boss),
        context.getString(R.string.notif_boss_second_text, (Rules.BOSS_CHALLENGE_DAMAGE * 100).toInt()), "boss",
    )

    fun limitNearing(context: Context, slot: Int, quest: String, minutesLeft: Int) = post(
        context, ID_LIMIT + slot, CH_REMINDERS, context.getString(R.string.notif_limit_title, quest),
        context.getString(R.string.notif_limit_text, minutesLeft), "today",
    )
}
