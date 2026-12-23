package com.lifup.app.ui.rewards

import androidx.compose.foundation.layout.Row
import com.lifup.app.LifUpApp
import com.lifup.app.domain.Core
import com.lifup.app.domain.CoreMood
import com.lifup.app.ui.components.CoreAvatar
import androidx.compose.runtime.remember
import androidx.compose.runtime.mutableStateListOf
import com.lifup.app.ui.defTitle
import com.lifup.app.ui.lang
import com.lifup.app.ui.questDetail
import com.lifup.app.ui.unitLabel
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.EmojiEvents
import androidx.compose.material.icons.rounded.Inventory2
import androidx.compose.material.icons.rounded.LockOpen
import androidx.compose.material.icons.rounded.LocalFireDepartment
import androidx.compose.material.icons.rounded.MilitaryTech
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material.icons.rounded.Whatshot
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import kotlinx.coroutines.launch
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.platform.LocalWindowInfo
import androidx.compose.ui.res.pluralStringResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.lifup.app.R
import com.lifup.app.domain.GameState
import com.lifup.app.domain.Reward
import com.lifup.app.domain.ToastKind
import com.lifup.app.domain.dismissReward
import com.lifup.app.ui.Feedback
import com.lifup.app.ui.LocalSnackbar
import com.lifup.app.ui.Sfx
import com.lifup.app.ui.accentRank
import com.lifup.app.ui.act
import com.lifup.app.ui.components.Panel
import com.lifup.app.ui.components.PrimaryButton
import com.lifup.app.ui.content
import com.lifup.app.ui.hero.BossFigure
import com.lifup.app.ui.hero.EchoEmblem
import com.lifup.app.ui.hero.EchoPortrait
import com.lifup.app.ui.hunterTitle
import com.lifup.app.ui.local
import com.lifup.app.ui.passiveText
import com.lifup.app.domain.Rules
import com.lifup.app.ui.shadowRankColor
import com.lifup.app.ui.shadowRankName
import com.lifup.app.ui.theme.Lif

/** Shows pending rewards one at a time: dialogs for big moments, snackbars for small notices. */
@Composable
fun RewardHost(s: GameState) {
    val context = LocalContext.current
    val snackbar = LocalSnackbar.current
    val reward = s.rewards.firstOrNull { it !is Reward.Toast }
    val toast = s.rewards.firstOrNull { it is Reward.Toast } as Reward.Toast?
    val toastText = toast?.let { toastMessage(s, it) }
    val window = LocalWindowInfo.current
    LaunchedEffect(toast?.id, reward?.id) {
        // Large rewards use a dialog. Leave brief notices queued until that dialog is gone so
        // their snackbar timer cannot run invisibly behind it.
        if (reward == null && toast != null && toastText != null) {
            // Sheets and dialogs are windows of their own: while one has the focus, the snackbar under it
            // can't be read, and the notice goes to the history as unread.
            var covered = !window.isWindowFocused
            val watch = launch { snapshotFlow { window.isWindowFocused }.collect { if (!it) covered = true } }
            snackbar.showSnackbar(toastText)
            watch.cancel()
            act { dismissReward(toast.id, seen = !covered) }
        }
    }

    val revealed = remember { mutableStateListOf<Long>() }
    reward ?: return
    LaunchedEffect(reward.id) {
        when (reward) {
            is Reward.LevelUp, is Reward.RankUp, is Reward.StreakMilestone, is Reward.Unlocked -> Feedback.play(context, Sfx.LEVEL)
            is Reward.BossDefeated, is Reward.AchievementUnlocked -> Feedback.play(context, Sfx.VICTORY)
            is Reward.BossSecondChallenge -> Feedback.play(context, Sfx.PENALTY)
            // Copies get a small cue; new common/rare echoes a bright one; rarer new echoes play during their reveal.
            is Reward.ShadowGained -> when {
                !reward.isNew -> Feedback.play(context, Sfx.QUEST)
                content.shadowById[reward.shadowId]?.deservesReveal() != true -> Feedback.play(context, Sfx.ECHO_NEW)
                else -> Unit
            }
            is Reward.DayReport -> if (reward.penalty != null && reward.penalty.absorbedBy == null && !reward.penalty.grace) Feedback.play(context, Sfx.PENALTY)
            else -> Unit
        }
        Feedback.buzz(context, strong = !(reward is Reward.ShadowGained && !reward.isNew))
    }
    val revealDef = (reward as? Reward.ShadowGained)?.takeIf { it.isNew && it.id !in revealed }?.let { content.shadowById[it.shadowId] }?.takeIf { it.deservesReveal() }
    if (revealDef != null) {
        EchoReveal(revealDef) { revealed += reward.id }
        return
    }
    // Achievements unlocked by the same action share one card instead of queueing up.
    val batch = if (reward is Reward.AchievementUnlocked) s.rewards.filterIsInstance<Reward.AchievementUnlocked>() else listOf(reward)
    val dismiss = { act { batch.forEach { dismissReward(it.id) } } }
    Dialog(onDismissRequest = dismiss, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Box(Modifier.padding(24.dp)) {
            when (reward) {
                is Reward.LevelUp -> RewardCard(Icons.Rounded.Star, Lif.colors.accent, stringResource(R.string.reward_level_title), stringResource(R.string.level_n, reward.level), dismiss, core = CoreMood.EXCITED) {
                    Line(stringResource(R.string.reward_gold, reward.gold), Lif.colors.gold)
                    reward.items.forEach { Line("+ " + content.itemById[it]?.name?.local().orEmpty()) }
                }
                is Reward.RankUp -> RewardCard(Icons.Rounded.MilitaryTech, accentRank(reward.rank), stringResource(R.string.reward_rank_title), "${reward.rank.label} · ${stringResource(hunterTitle(reward.rank))}", dismiss, core = CoreMood.HAPPY) {
                    Line(stringResource(R.string.reward_rank_text), Lif.colors.muted)
                }
                is Reward.ShadowGained -> {
                    val def = content.shadowById[reward.shadowId]
                    RewardCard(null, def?.let { shadowRankColor(it.rank) } ?: Lif.colors.purple,
                        stringResource(if (reward.isNew) R.string.reward_shadow_new else R.string.reward_shadow_copy),
                        def?.name?.local().orEmpty(), dismiss) {
                        if (def != null) {
                            EchoPortrait(def, 180.dp)
                            Line(stringResource(shadowRankName(def.rank)) + " · " + stringResource(R.string.level_short, s.owned(def.id)?.level ?: 1), shadowRankColor(def.rank))
                            Line(passiveText(def.passive, Rules.passiveValue(def, s.owned(def.id)?.level ?: 1, s.player.level)), Lif.colors.accent)
                            if (!reward.isNew) Line(stringResource(R.string.reward_copies, reward.copies), Lif.colors.muted)
                            reward.origin?.let { Line(echoReason(it, reward.originRef), Lif.colors.text) }
                        }
                    }
                }
                is Reward.BossDefeated -> RewardCard(null, Lif.colors.red, stringResource(R.string.reward_boss_title), content.bossById[reward.bossId]?.title?.local().orEmpty(), dismiss) {
                    content.bossById[reward.bossId]?.let { BossFigure(it, 160.dp, defeated = false) }
                    Line("+${reward.xp} XP", Lif.colors.accent)
                    Line(stringResource(R.string.reward_gold, reward.gold), Lif.colors.gold)
                    reward.items.forEach { Line("+ " + content.itemById[it]?.name?.local().orEmpty()) }
                }
                is Reward.BossSecondChallenge -> {
                    val second = s.boss?.second?.takeIf { s.boss.bossId == reward.bossId }
                    RewardCard(Icons.Rounded.Whatshot, Lif.colors.red, stringResource(R.string.reward_boss_second_title), content.bossById[reward.bossId]?.title?.local().orEmpty(), dismiss) {
                        second?.let { Line(questDetail(it, lang(), unitLabel(it.unit)), Lif.colors.text) }
                        Line(stringResource(R.string.reward_boss_second_text, (Rules.BOSS_CHALLENGE_DAMAGE * 100).toInt()), Lif.colors.gold)
                    }
                }
                is Reward.AchievementUnlocked -> AchievementCard(batch.filterIsInstance<Reward.AchievementUnlocked>(), dismiss)
                is Reward.StreakMilestone -> RewardCard(Icons.Rounded.LocalFireDepartment, Lif.colors.red, stringResource(R.string.reward_streak_title), stringResource(R.string.days_in_a_row, reward.days), dismiss, core = CoreMood.HAPPY) {
                    if (reward.gold > 0) Line(stringResource(R.string.reward_gold, reward.gold), Lif.colors.gold)
                    reward.items.forEach { Line("+ " + content.itemById[it]?.name?.local().orEmpty()) }
                }
                is Reward.ChestOpened -> RewardCard(Icons.Rounded.Inventory2, Lif.colors.gold, stringResource(R.string.reward_chest_title), "", dismiss) {
                    if (reward.gold > 0) Line(stringResource(R.string.reward_gold, reward.gold), Lif.colors.gold)
                    if (reward.xp > 0) Line("+${reward.xp} XP", Lif.colors.accent)
                    reward.itemId?.let { Line("+ " + content.itemById[it]?.name?.local().orEmpty()) }
                }
                is Reward.DayReport -> DayReportCard(reward, dismiss)
                is Reward.WelcomeBack -> RewardCard(null, Lif.colors.accent, stringResource(R.string.welcome_back_title), pluralStringResource(R.plurals.welcome_back_days, reward.days, reward.days), dismiss, core = CoreMood.HAPPY) {
                    Line(stringResource(R.string.welcome_back_text))
                    if (reward.bestStreak > 0) Line(stringResource(R.string.welcome_back_best, pluralStringResource(R.plurals.days_count, reward.bestStreak, reward.bestStreak)), Lif.colors.gold)
                    if (reward.xpLost > 0 || reward.goldLost > 0) Line(stringResource(R.string.welcome_back_cost, reward.xpLost, reward.goldLost), Lif.colors.muted)
                }
                is Reward.Unlocked -> RewardCard(Icons.Rounded.LockOpen, Lif.colors.accent, stringResource(R.string.reward_unlock_title), "", dismiss, core = CoreMood.EXCITED) {
                    reward.features.forEach { f ->
                        Line(stringResource(com.lifup.app.ui.components.featureName(f)), Lif.colors.accent)
                        Line(stringResource(com.lifup.app.ui.components.featureHint(f)), Lif.colors.muted)
                    }
                }
                is Reward.WeekReport -> WeekReportCard(s, reward, dismiss)
                is Reward.MonthReport -> MonthReportCard(s, reward, dismiss)
                is Reward.Toast -> Unit
            }
        }
    }
}

@Composable
internal fun RewardCard(icon: ImageVector?, color: Color, title: String, subtitle: String, onContinue: () -> Unit, core: CoreMood? = null, body: @Composable () -> Unit) {
    Panel(border = color.copy(alpha = 0.7f), padding = androidx.compose.foundation.layout.PaddingValues(24.dp)) {
        // Only the content scrolls: a long week or month report keeps "Continue" on screen instead of under the fold.
        Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
            Column(
                Modifier.fillMaxWidth().weight(1f, fill = false).verticalScroll(rememberScrollState()),
                horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp),
            ) {
                if (core != null) CoreAvatar(Core.stage(LifUpApp.store.state.collectAsState().value), core, 96.dp, glow = color)
                else if (icon != null) Icon(icon, null, tint = color, modifier = Modifier.padding(bottom = 4.dp).height(44.dp).width(44.dp))
                Text(title.uppercase(), style = MaterialTheme.typography.titleSmall, color = color, textAlign = TextAlign.Center)
                if (subtitle.isNotEmpty()) Text(subtitle, style = MaterialTheme.typography.headlineSmall, textAlign = TextAlign.Center)
                Spacer(Modifier.height(4.dp))
                body()
            }
            Spacer(Modifier.height(16.dp))
            PrimaryButton(stringResource(R.string.continue_), onClick = onContinue, modifier = Modifier.fillMaxWidth(), color = color)
        }
    }
}

@Composable
private fun Line(text: String, color: Color = Lif.colors.text) {
    Text(text, style = MaterialTheme.typography.bodyLarge, color = color, textAlign = TextAlign.Center)
}

@Composable
internal fun toastMessage(s: GameState, t: Reward.Toast): String {
    val shadowName = content.shadowById[t.arg]?.name?.local() ?: t.arg
    val itemName = content.itemById[t.arg]?.name?.local() ?: t.arg
    return when (t.kind) {
        ToastKind.LEVEL_UP -> stringResource(R.string.toast_level, t.arg)
        ToastKind.ITEM_FOUND -> stringResource(R.string.toast_item_found, itemName)
        ToastKind.PENALTY_CLEARED -> stringResource(R.string.toast_penalty_cleared)
        ToastKind.FOCUS_DONE -> t.arg.split(':').let { (min, xp) -> // older toasts carry minutes only
            if (xp.toIntOrNull()?.takeIf { it > 0 } != null) stringResource(R.string.toast_focus_done_xp, min, xp) else stringResource(R.string.toast_focus_done, min)
        }
        ToastKind.FOCUS_LOST -> stringResource(R.string.toast_focus_lost, t.arg)
        ToastKind.BOSS_ESCAPED -> stringResource(R.string.toast_boss_escaped, content.bossById[t.arg]?.title?.local() ?: t.arg)
        ToastKind.BOSS_REVIVED -> stringResource(R.string.toast_boss_revived, content.bossById[t.arg]?.title?.local() ?: t.arg)
        ToastKind.PORTAL_ESCAPED -> stringResource(R.string.toast_portal_escaped)
        ToastKind.PORTAL_CLEARED -> stringResource(R.string.toast_portal_cleared)
        ToastKind.SHADOW_UPGRADED -> stringResource(R.string.toast_shadow_upgraded, shadowName)
        ToastKind.PASSIVE_FIRED -> stringResource(R.string.toast_passive_fired, shadowName)
        ToastKind.BUFF_ACTIVE -> stringResource(R.string.toast_buff, itemName)
        ToastKind.WEEK_GOAL -> stringResource(R.string.toast_week_goal, defTitle(s, t.arg))
        ToastKind.LOAD_UP -> stringResource(R.string.toast_load_up, t.arg.toIntOrNull() ?: 0)
        ToastKind.LOAD_DOWN -> stringResource(R.string.toast_load_down, t.arg.toIntOrNull() ?: 0)
        ToastKind.ACHIEVEMENT -> stringResource(R.string.toast_achievement, content.achievementById[t.arg]?.title?.local().orEmpty(), com.lifup.app.domain.achievementGold(1))
        ToastKind.REDEEMED -> t.arg.split(':').let { parts ->
            stringResource(R.string.toast_redeemed, content.shadowById[parts[0]]?.name?.local().orEmpty(), parts.getOrNull(1)?.toIntOrNull() ?: 0, parts.getOrNull(2)?.toIntOrNull() ?: 0)
        }
        ToastKind.BOSS_HIT -> ""
        ToastKind.PAIR_BOTH, ToastKind.PAIR_CUT, ToastKind.PAIR_MISSED -> t.arg.split(':').let { parts ->
            // The name may hold a colon itself: xp and gold are always the last two.
            val name = parts.dropLast(2).joinToString(":").ifBlank { "?" }
            val xp = parts.getOrNull(parts.size - 2)?.toIntOrNull() ?: 0
            val gold = parts.lastOrNull()?.toIntOrNull() ?: 0
            stringResource(
                when (t.kind) {
                    ToastKind.PAIR_BOTH -> R.string.toast_pair_both
                    ToastKind.PAIR_CUT -> R.string.toast_pair_cut
                    else -> R.string.toast_pair_missed
                },
                name, xp, gold,
            )
        }
        ToastKind.PAIR_PARTNER_LEFT -> stringResource(R.string.toast_pair_partner_left, t.arg.ifBlank { "?" })
        ToastKind.PAIR_STREAK_HELD, ToastKind.PAIR_STREAK_BACK -> stringResource(
            if (t.kind == ToastKind.PAIR_STREAK_HELD) R.string.toast_pair_streak_held else R.string.toast_pair_streak_back,
            t.arg.substringBeforeLast(':').ifBlank { "?" }, t.arg.substringAfterLast(':').toIntOrNull() ?: 0,
        )
        ToastKind.PAIR_CUT_GRACE -> stringResource(R.string.toast_pair_cut_grace, t.arg.ifBlank { "?" })
        ToastKind.PAIR_MISSED_GRACE -> stringResource(R.string.toast_pair_missed_grace, t.arg.ifBlank { "?" })
        ToastKind.CORE_SKIN -> stringResource(
            R.string.toast_core_skin,
            com.lifup.app.domain.CoreSkin.entries.firstOrNull { it.name == t.arg }?.let { stringResource(com.lifup.app.ui.hero.skinName(it)) } ?: t.arg,
        )
        ToastKind.PAIR_BOTH_CAPPED -> stringResource(R.string.toast_pair_both_capped, t.arg.ifBlank { "?" })
        ToastKind.PAIR_PAUSED_SELF -> stringResource(R.string.toast_pair_paused_self, t.arg.ifBlank { "?" })
        ToastKind.PAIR_PAUSED_PARTNER -> stringResource(R.string.toast_pair_paused_partner, t.arg.ifBlank { "?" })
        ToastKind.PAIR_UNKNOWN -> stringResource(R.string.toast_pair_unknown, t.arg.ifBlank { "?" })
    }
}

/** One card for every achievement unlocked at once: each with its tier, then the rewards summed up. */
@Composable
private fun AchievementCard(unlocked: List<Reward.AchievementUnlocked>, dismiss: () -> Unit) {
    val first = content.achievementById[unlocked.first().achievementId]
    val title = if (unlocked.size == 1) first?.title?.local().orEmpty() else stringResource(R.string.reward_achievements_n, unlocked.size)
    val medal = unlocked.singleOrNull()?.takeIf { first?.stat == com.lifup.app.domain.StatKey.CORE_FORMS }
    RewardCard(if (medal != null) null else Icons.Rounded.EmojiEvents, Lif.colors.gold, stringResource(R.string.reward_achievement_title), title, dismiss) {
        if (medal != null) com.lifup.app.ui.hero.AchievementIcon(first, medal.tier, 96.dp)
        unlocked.forEach { a ->
            val def = content.achievementById[a.achievementId]
            val tier = stringResource(R.string.tier_n, a.tier, def?.tiers?.size ?: a.tier)
            Line(if (unlocked.size == 1) tier else "${def?.title?.local().orEmpty()} · $tier", Lif.colors.muted)
        }
        Line(stringResource(R.string.reward_gold, unlocked.sumOf { it.gold }), Lif.colors.gold)
        unlocked.flatMap { it.items }.groupingBy { it }.eachCount().forEach { (id, n) ->
            Line("+ " + content.itemById[id]?.name?.local().orEmpty() + if (n > 1) " ×$n" else "")
        }
        unlocked.mapNotNull { a -> a.shadowId?.let { content.shadowById[it] } }.forEach {
            Row(verticalAlignment = Alignment.CenterVertically) {
                EchoEmblem(it, known = true, size = 56.dp)
                Spacer(Modifier.width(10.dp))
                Line(stringResource(R.string.reward_echo, it.name.local()), Lif.colors.purple)
            }
        }
    }
}

/** Why this echo arrived: the perfect day, the boss, the achievement… */
@Composable
private fun echoReason(origin: com.lifup.app.domain.EchoOrigin, ref: String?): String = when (origin) {
    com.lifup.app.domain.EchoOrigin.PERFECT_DAY -> stringResource(R.string.reason_perfect_day)
    com.lifup.app.domain.EchoOrigin.PORTAL -> stringResource(R.string.reason_portal)
    com.lifup.app.domain.EchoOrigin.ESSENCE -> stringResource(R.string.reason_essence)
    com.lifup.app.domain.EchoOrigin.SHOP -> stringResource(R.string.reason_shop)
    com.lifup.app.domain.EchoOrigin.ACHIEVEMENT -> stringResource(R.string.reason_achievement, content.achievementById[ref]?.title?.local().orEmpty())
    com.lifup.app.domain.EchoOrigin.STREAK -> stringResource(R.string.reason_streak, ref?.toIntOrNull() ?: 0)
    com.lifup.app.domain.EchoOrigin.BOSS -> stringResource(R.string.reason_boss, content.bossById[ref]?.title?.local().orEmpty())
    com.lifup.app.domain.EchoOrigin.LEVEL -> stringResource(R.string.reason_level, ref?.toIntOrNull() ?: 0)
}
