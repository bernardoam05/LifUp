package com.lifup.app.ui.hero

import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.Lock
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.material.icons.rounded.Paid
import androidx.compose.runtime.setValue
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.lifup.app.R
import com.lifup.app.domain.Core
import com.lifup.app.domain.CoreMood
import com.lifup.app.domain.GameState
import com.lifup.app.domain.updateSettings
import com.lifup.app.ui.accentRank
import com.lifup.app.ui.act
import com.lifup.app.ui.content
import com.lifup.app.domain.wearSkin
import com.lifup.app.domain.buySkin
import com.lifup.app.domain.price
import com.lifup.app.domain.wearPaint
import com.lifup.app.domain.shownPaint
import androidx.annotation.StringRes
import com.lifup.app.ui.components.CoreAvatar
import com.lifup.app.ui.theme.Lif

val CORE_STAGE_NAMES = listOf(R.string.core_stage_1, R.string.core_stage_2, R.string.core_stage_3, R.string.core_stage_4, R.string.core_stage_5, R.string.core_stage_6)

/** Picks the Core's form among the unlocked ones (or "automatic": always the latest); locked ones show the rank they need. */
@OptIn(ExperimentalMaterial3Api::class, ExperimentalLayoutApi::class)
@Composable
fun CoreSheet(s: GameState, onDismiss: () -> Unit) {
    val c = Lif.colors
    val unlocked = Core.unlocked(s)
    val shown = Core.stage(s)
    val auto = s.settings.coreStage == null || s.settings.coreStage!! > unlocked
    ModalBottomSheet(onDismissRequest = onDismiss, sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true), containerColor = c.panel) {
        Column(
            Modifier.verticalScroll(rememberScrollState()).padding(horizontal = 20.dp).padding(bottom = 24.dp).navigationBarsPadding(),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                CoreAvatar(shown, CoreMood.HAPPY, 72.dp)
                Column(Modifier.padding(start = 12.dp).weight(1f)) {
                    Text(stringResource(R.string.core_appearance), style = MaterialTheme.typography.titleLarge)
                    Text(stringResource(R.string.core_appearance_hint), style = MaterialTheme.typography.bodySmall, color = c.muted)
                }
            }
            FilterChip(selected = auto, onClick = { act { updateSettings { it.copy(coreStage = null) } } }, label = { Text(stringResource(R.string.core_auto)) })
            // The launcher icon follows the form (switched when the app goes to the background), unless kept fixed.
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text(stringResource(R.string.core_icon_follows), style = MaterialTheme.typography.bodyMedium)
                    Text(stringResource(R.string.core_icon_follows_hint), style = MaterialTheme.typography.bodySmall, color = c.muted)
                }
                androidx.compose.material3.Switch(
                    checked = !s.settings.fixedIcon,
                    onCheckedChange = { on -> act { updateSettings { it.copy(fixedIcon = !on) } } },
                )
            }
            FlowRow(horizontalArrangement = Arrangement.spacedBy(10.dp), verticalArrangement = Arrangement.spacedBy(10.dp), maxItemsInEachRow = 3) {
                for (stage in 1..Core.STAGES) {
                    val open = stage <= unlocked
                    val selected = !auto && stage == shown
                    val rank = Core.rankFor(stage)
                    Column(
                        Modifier.width(96.dp).clip(RoundedCornerShape(12.dp))
                            .border(if (selected) 2.dp else 1.dp, if (selected) c.accent else c.border, RoundedCornerShape(12.dp))
                            .clickable(enabled = open) { act { updateSettings { it.copy(coreStage = stage) } } }
                            .padding(vertical = 8.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                    ) {
                        Box(contentAlignment = Alignment.Center) {
                            CoreAvatar(stage, CoreMood.NEUTRAL, 72.dp, locked = !open, animate = selected || (auto && stage == shown), bust = false)
                            if (!open) Icon(Icons.Rounded.Lock, null, tint = c.dim, modifier = Modifier.size(18.dp))
                        }
                        Text(stringResource(CORE_STAGE_NAMES[stage - 1]), style = MaterialTheme.typography.labelLarge, color = if (open) c.text else c.dim, textAlign = TextAlign.Center)
                        Text(
                            stringResource(R.string.core_rank, rank.label), style = MaterialTheme.typography.labelSmall,
                            color = if (open) accentRank(rank) else c.dim,
                        )
                    }
                }
            }
            CorePaints(s, shown, onDismiss)
            CoreSkins(s, shown)
        }
    }
}

@StringRes
fun skinName(skin: com.lifup.app.domain.CoreSkin) = when (skin) {
    com.lifup.app.domain.CoreSkin.PUMPKIN -> R.string.core_skin_pumpkin
    com.lifup.app.domain.CoreSkin.SCARF -> R.string.core_skin_scarf
    com.lifup.app.domain.CoreSkin.PARTY_HAT -> R.string.core_skin_party_hat
    com.lifup.app.domain.CoreSkin.FLOWER_CROWN -> R.string.core_skin_flower_crown
    com.lifup.app.domain.CoreSkin.SUNGLASSES -> R.string.core_skin_sunglasses
    com.lifup.app.domain.CoreSkin.HUNTER_CROWN -> R.string.core_skin_hunter_crown
    com.lifup.app.domain.CoreSkin.HEADPHONES -> R.string.core_skin_headphones
    com.lifup.app.domain.CoreSkin.ADVENTURER_BAND -> R.string.core_skin_adventurer_band
}

/** Accessories: the ones won from seasonal bosses to wear, the others with the event that gives them. */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun CoreSkins(s: GameState, stage: Int) {
    val c = Lif.colors
    Text(stringResource(R.string.core_skins), style = MaterialTheme.typography.titleMedium, modifier = Modifier.padding(top = 8.dp))
    Text(stringResource(R.string.core_skins_hint), style = MaterialTheme.typography.bodySmall, color = c.muted)
    val fmt = java.time.format.DateTimeFormatter.ofPattern("d MMM")
    var buying by remember { mutableStateOf<com.lifup.app.domain.CoreSkin?>(null) }
    buying?.let { skin ->
        val cost = s.price(content, skin.goldCost ?: 0, System.currentTimeMillis())
        com.lifup.app.ui.components.ConfirmDialog(
            title = stringResource(R.string.buy_confirm_title),
            text = stringResource(R.string.buy_confirm_text, stringResource(skinName(skin)), cost, s.player.gold - cost),
            confirm = stringResource(R.string.buy),
            onConfirm = { act { buySkin(skin) } },
            onDismiss = { buying = null },
        )
    }
    FlowRow(horizontalArrangement = Arrangement.spacedBy(10.dp), verticalArrangement = Arrangement.spacedBy(10.dp), maxItemsInEachRow = 3) {
        (listOf<com.lifup.app.domain.CoreSkin?>(null) + com.lifup.app.domain.CoreSkin.entries).forEach { skin ->
            val owned = skin == null || skin in s.coreSkins
            val selected = s.settings.coreSkin == skin
            Column(
                Modifier.width(96.dp).clip(RoundedCornerShape(12.dp))
                    .border(if (selected) 2.dp else 1.dp, if (selected) c.accent else c.border, RoundedCornerShape(12.dp))
                    .clickable(enabled = owned) { act { wearSkin(skin) } }
                    .padding(vertical = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Box(contentAlignment = Alignment.Center) {
                    CoreAvatar(stage, CoreMood.NEUTRAL, 64.dp, animate = false, skin = skin, locked = !owned)
                    if (!owned) Icon(Icons.Rounded.Lock, null, tint = c.dim, modifier = Modifier.size(18.dp))
                }
                Text(
                    if (skin == null) stringResource(R.string.core_skin_none) else stringResource(skinName(skin)),
                    style = MaterialTheme.typography.labelMedium, color = if (owned) c.text else c.dim, textAlign = TextAlign.Center,
                )
                if (!owned && skin?.goldCost != null) {
                    val cost = s.price(content, skin.goldCost, System.currentTimeMillis())
                    androidx.compose.material3.TextButton(onClick = { buying = skin }, enabled = s.player.gold >= cost) {
                        Icon(Icons.Rounded.Paid, null, tint = if (s.player.gold >= cost) c.gold else c.dim, modifier = Modifier.size(14.dp))
                        Text(" $cost", color = if (s.player.gold >= cost) c.gold else c.dim)
                    }
                }
                if (!owned) skin?.bossId?.let(content.bossById::get)?.season?.let { season ->
                    val from = java.time.MonthDay.parse("--" + season.from).atYear(2000).format(fmt)
                    val to = java.time.MonthDay.parse("--" + season.to).atYear(2000).format(fmt)
                    Text("$from – $to", style = MaterialTheme.typography.labelSmall, color = c.dim, textAlign = TextAlign.Center)
                }
            }
        }
    }
}

@StringRes
fun paintName(p: com.lifup.app.domain.CorePaint) = when (p) {
    com.lifup.app.domain.CorePaint.AURORA -> R.string.core_paint_aurora
    com.lifup.app.domain.CorePaint.SHADOW -> R.string.core_paint_shadow
    com.lifup.app.domain.CorePaint.CRYSTAL -> R.string.core_paint_crystal
    com.lifup.app.domain.CorePaint.GHOST -> R.string.core_paint_ghost
    com.lifup.app.domain.CorePaint.LAVA -> R.string.core_paint_lava
    com.lifup.app.domain.CorePaint.GALAXY -> R.string.core_paint_galaxy
    com.lifup.app.domain.CorePaint.CLOCKWORK -> R.string.core_paint_clockwork
    com.lifup.app.domain.CorePaint.ABYSSAL_OCEAN -> R.string.core_paint_abyssal_ocean
    com.lifup.app.domain.CorePaint.SAKURA_PORCELAIN -> R.string.core_paint_sakura_porcelain
}

/** CoreQuest+ skins: the rank colours or a full-Core paint; without CoreQuest+ they show, locked. */
@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun CorePaints(s: GameState, stage: Int, closeSheet: () -> Unit) {
    val c = Lif.colors
    val openPlus = com.lifup.app.ui.LocalOpenPlus.current
    Text(stringResource(R.string.core_paints), style = MaterialTheme.typography.titleMedium, modifier = Modifier.padding(top = 8.dp))
    Text(stringResource(if (s.plus) R.string.core_paints_hint else R.string.core_paints_plus), style = MaterialTheme.typography.bodySmall, color = c.muted)
    FlowRow(horizontalArrangement = Arrangement.spacedBy(10.dp), verticalArrangement = Arrangement.spacedBy(10.dp), maxItemsInEachRow = 3) {
        (listOf<com.lifup.app.domain.CorePaint?>(null) + com.lifup.app.domain.CorePaint.entries).forEach { paint ->
            val usable = paint == null || s.plus
            val selected = s.shownPaint == paint
            Column(
                Modifier.width(96.dp).clip(RoundedCornerShape(12.dp))
                    .border(if (selected) 2.dp else 1.dp, if (selected) c.accent else c.border, RoundedCornerShape(12.dp))
                    .clickable { if (usable) act { wearPaint(paint) } else { closeSheet(); openPlus() } }
                    .padding(vertical = 8.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Box(contentAlignment = Alignment.Center) {
                    CoreAvatar(stage, CoreMood.NEUTRAL, 64.dp, animate = false, skin = null, paint = paint)
                    if (!usable) Icon(Icons.Rounded.Lock, null, tint = c.gold, modifier = Modifier.align(Alignment.TopEnd).size(16.dp))
                }
                Text(
                    if (paint == null) stringResource(R.string.core_paint_none) else stringResource(paintName(paint)),
                    style = MaterialTheme.typography.labelMedium, color = if (usable) c.text else c.dim, textAlign = TextAlign.Center,
                )
            }
        }
    }
}
