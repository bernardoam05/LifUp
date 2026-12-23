package com.lifup.app.domain

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

@Serializable
enum class Rigor { EASY, NORMAL, HARD }

@Serializable
/** [WEEKLY]: an "N times a week" mission on a day it doesn't count yet (doing it still counts). */
enum class QuestOrigin { DAILY, EXTRA, PENALTY, BOSS, PORTAL, WEEKLY, PAIR }

@Serializable
enum class QuestStatus { OPEN, DONE, FAILED }

/** Difficulty letter shown on a quest card, derived from its base XP. */
@Serializable
enum class QuestRank { E, D, C, B, A, S }

@Serializable
data class Attributes(val str: Int = 0, val agi: Int = 0, val int: Int = 0, val vit: Int = 0)

@Serializable
data class Player(
    val name: String = "",
    val level: Int = 1,
    val xp: Int = 0,
    val gold: Int = 0,
    val attrXp: Attributes = Attributes(),
    val streak: Int = 0,
    val bestStreak: Int = 0,
)

@Serializable
data class Quest(
    val id: String,
    val defId: String,
    val origin: QuestOrigin,
    val type: QuestType,
    val title: L10n,
    val description: L10n,
    val unit: String,
    val target: Double,
    val progress: Double = 0.0,
    val xp: Int,
    val gold: Int,
    val rank: QuestRank,
    val status: QuestStatus = QuestStatus.OPEN,
    val xpGained: Int = 0,
    val goldGained: Int = 0,
    val auto: AutoKind? = null,
    /** Set when an automatic mission is undone: the phone stops filling it for the rest of the day. */
    val autoOff: Boolean = false,
    val pomodoro: Boolean = false,
    /** Boss HP this quest removed, given back if it is undone. */
    val bossDamage: Int = 0,
    /** What the squad's passives added when it was completed, taken back on undo. */
    val squad: SquadGain = SquadGain(),
    val fromHour: Int? = null,
    /** Target adjustment applied when the quest was built (see [Adapt]). */
    val adapt: Int = 0,
    /** Weekly goal of an "N times a week" mission; null for everyday ones. */
    val perWeek: Int? = null,
    /** Today's suggestion for an open-ended mission. */
    val prompt: L10n? = null,
    /** The family it belongs to (from its definition); older saves fall back to the type. */
    val group: DrawGroup? = null,
    /** Hour it was completed at, so an undo takes back the early or night tally it made. */
    val doneHour: Int? = null,
    /** Its item roll has happened: completing it again after an undo doesn't roll again. */
    val dropRolled: Boolean = false,
    /** An hourglass doubled it; an undo hands the doubling back. */
    val doubled: Boolean = false,
    /** It hit the boss's weakness, one of the day's few such hits. */
    val bossWeak: Boolean = false,
)

@Serializable
data class SideQuest(
    val id: String,
    val title: String,
    val createdDay: String,
    val rank: QuestRank,
    val xp: Int,
    val gold: Int,
    val done: Boolean = false,
    val xpGained: Int = 0,
    val goldGained: Int = 0,
    val bossDamage: Int = 0,
    val squad: SquadGain = SquadGain(),
    /** When to remind about it, once. */
    val remindAt: Long? = null,
    /** Whether it counts for its day, as "side quests count" stood when it was written; null on older saves (the setting decides). */
    val counts: Boolean? = null,
)

/** [minute]: minutes after midnight. [since]: when it was set, so a time already past that day doesn't ring at once. */
@Serializable
data class MissionReminder(val minute: Int, val since: Long)

/** XP and gold the squad's passives added (or saved), and the times one saved a streak or a penalty. */
@Serializable
data class SquadGain(val xp: Int = 0, val gold: Int = 0, val saves: Int = 0) {
    operator fun plus(o: SquadGain) = SquadGain(xp + o.xp, gold + o.gold, saves + o.saves)
    operator fun minus(o: SquadGain) = SquadGain(xp - o.xp, gold - o.gold, saves - o.saves)
    fun isEmpty() = xp <= 0 && gold <= 0 && saves <= 0
}

@Serializable
data class Penalty(
    val active: Boolean = false,
    val quests: List<Quest> = emptyList(),
    val blockStart: Long = 0,
    val blockEnd: Long = 0,
    /** What the failed day cost, part of which redemption echoes give back when the penalty's missions are cleared. */
    val xpLost: Int = 0,
    val goldLost: Int = 0,
)

@Serializable
data class BossState(
    val weekKey: String,
    val bossId: String,
    val maxHp: Int,
    val hp: Int,
    val challenge: Quest,
    val endsAt: Long,
    /** The mid-week challenge, once it has arrived. */
    val second: Quest? = null,
    /** The player has opened the mid-week challenge, so the card stops flagging it as new. */
    val secondSeen: Boolean = false,
    val defeated: Boolean = false,
    /** XP and gold the kill paid, taken back if an undo revives the boss. */
    val spoils: BossSpoils? = null,
    /** Chest and shadow were already given; a revived boss only pays XP and gold again. */
    val lootGiven: Boolean = false,
    /** The family whose missions hit it harder (see [Rules.BOSS_WEAK_BONUS]); null on older saves. */
    val weakness: DrawGroup? = null,
    /** Damage dealt beyond its health, at the kill and after: an undo eats into this before the boss comes back. */
    val overkill: Int = 0,
)

fun BossState.challenges() = listOfNotNull(challenge, second)

/** All the damage it has taken, past its health included. */
fun BossState.taken() = maxHp - hp + overkill

@Serializable
data class BossSpoils(val xp: Int, val gold: Int)

@Serializable
data class PortalState(val quest: Quest, val opensAt: Long, val expiresAt: Long)

@Serializable
data class OwnedShadow(
    val id: String,
    val level: Int = 1,
    val copies: Int = 0,
    /** How and when this echo first joined: null on saves from before it was recorded. */
    val origin: EchoOrigin? = null,
    /** The boss, achievement or streak length behind [origin]. */
    val originRef: String? = null,
    val obtainedOn: String? = null,
)

@Serializable
enum class EchoOrigin { PERFECT_DAY, PORTAL, ESSENCE, SHOP, ACHIEVEMENT, STREAK, BOSS, LEVEL }

@Serializable
data class Buff(val itemId: String, val stat: String, val value: Double, val expiresAt: Long)

@Serializable
data class ShopState(
    val weekKey: String = "",
    val stock: Map<String, Int> = emptyMap(),
    val shadowOffers: List<String> = emptyList(),
    /** The day [shadowOffers] were drawn for: they rotate daily, the item stock weekly. */
    val offersDay: String = "",
    /** Purchases whose price grows during the day (currently the chest), reset at local midnight. */
    val purchasesDay: String = "",
    val dailyPurchases: Map<String, Int> = emptyMap(),
)

@Serializable
data class PomodoroPlan(
    val workMin: Int,
    val breakMin: Int,
    val rounds: Int,
    /** Longer break after every [longEvery] work blocks; 0 = off. */
    val longBreakMin: Int = 0,
    val longEvery: Int = 4,
)

@Serializable
data class FocusSession(
    val startedAt: Long,
    /** Planned length in minutes for a plain timer; ignored when [pomodoro] is set. */
    val minutes: Int,
    val pomodoro: PomodoroPlan? = null,
    val strict: Boolean = false,
    val blockApps: Boolean = true,
    val ambient: String? = null,
    /** The one focus mission this session counts for; null = free session. */
    val questId: String? = null,
    /** No set length: counts until the user stops (capped at [Rules.OPEN_SESSION_MAX_MIN]). */
    val open: Boolean = false,
)

@Serializable
data class Settings(
    val rigor: Rigor = Rigor.NORMAL,
    /** A difficulty picked today: it takes over when the next day opens, so today can't be made easier at 23:59. */
    val rigorNext: Rigor? = null,
    /** The hour the day ends at, for those up past midnight: 0 = midnight, up to [Rules.MAX_DAY_END]. */
    val dayEndHour: Int = 0,
    /** null = automatic by rigor and level. */
    val dailyPoolOverride: Int? = null,
    /** Attributes the player wants to grow most: their missions come up twice as often. */
    val focusAttrs: Set<Attr> = emptySet(),
    /** "Catch up": the focus follows the attributes that fell behind, worked out every day. */
    val catchUp: Boolean = false,
    /** "Random": a plain draw from the whole pool, without balancing the families. */
    val randomDraw: Boolean = false,
    val blockOnPenalty: Boolean = false,
    /** Silences the phone (Do Not Disturb) during focus phases, when the system allows it. */
    val dndFocus: Boolean = false,
    val sidePenalize: Boolean = false,
    val sound: Boolean = true,
    val vibration: Boolean = true,
    val notifications: Boolean = true,
    val reminderHour: Int = 21,
    val focusMinutes: Int = 25,
    val pomodoroWork: Int = 25,
    val pomodoroBreak: Int = 5,
    val pomodoroRounds: Int = 4,
    val pomodoroLongBreak: Int = 15,
    val pomodoroLongEvery: Int = 4,
    val blockedApps: List<String> = emptyList(),
    /** Used to turn steps into distance. */
    val heightCm: Int = 170,
    /** null = follows the hunter rank. */
    val themeRank: HunterRank? = null,
    /** The Core's form the player picked (1..[Core.STAGES]); null = the most evolved one unlocked. */
    val coreStage: Int? = null,
    /** Keeps the first form's launcher icon instead of following the Core's. */
    val fixedIcon: Boolean = false,
    /** The accessory the Core wears (see Skins.kt); null = none. */
    val coreSkin: CoreSkin? = null,
    /** CoreQuest+: hours when the blocked apps stay blocked without a focus session. */
    val blockWindows: List<BlockWindow> = emptyList(),
    /** CoreQuest+: the Core's skin; null = its rank colours. */
    val corePaint: CorePaint? = null,
)

@Serializable
data class DailyFlags(
    val day: String = "",
    val swapsUsed: Int = 0,
    val extrasAdded: Int = 0,
    val extractionDone: Boolean = false,
    val sideRewarded: Int = 0,
    val rest: Boolean = false,
    /** Highest step count read today; added to the lifetime total when the day closes. */
    val steps: Int = 0,
    /** Focus minutes already paid in XP (and gold) today, which has a daily cap. */
    val focusPaidMin: Double = 0.0,
    /** Today is part of a pause: a rest day that doesn't use up the week's rest. */
    val paused: Boolean = false,
    /** Missions swapped away today: a later swap or extra doesn't hand them back. */
    val swappedOut: List<String> = emptyList(),
    /** Today's last screen and distraction-app readings, so a measured limit isn't handed out already spent. */
    val screenMinutes: Double? = null,
    val distractionMinutes: Double? = null,
)

@Serializable
data class QuestRecord(val note: String = "", val count: Int = 0)

@Serializable
data class MissionTimer(val runningSince: Long = 0, val accumulatedMs: Long = 0) {
    val running get() = runningSince > 0
    fun elapsed(now: Long) = accumulatedMs + if (running) now - runningSince else 0
}

@Serializable
data class DayLog(
    val day: String, val done: Int, val total: Int, val perfect: Boolean, val penalty: Boolean, val rest: Boolean, val passed: Boolean = false,
    /** Side quests that counted as failures ("side quests count"), shown so a 5/5 day that failed makes sense. */
    val sideMissed: Int = 0,
)

@Serializable
data class PenaltyInfo(val failed: Int, val total: Int, val xpLost: Int, val goldLost: Int, val quests: Int, val absorbedBy: String? = null, val grace: Boolean = false)

@Serializable
sealed interface Reward {
    val id: Long

    @Serializable @SerialName("level")
    data class LevelUp(override val id: Long, val level: Int, val gold: Int, val items: List<String>) : Reward

    @Serializable @SerialName("rank")
    data class RankUp(override val id: Long, val rank: HunterRank) : Reward

    @Serializable @SerialName("shadow")
    data class ShadowGained(
        override val id: Long,
        val shadowId: String,
        val isNew: Boolean,
        val copies: Int,
        val source: SourceType,
        val origin: EchoOrigin? = null,
        val originRef: String? = null,
    ) : Reward

    @Serializable @SerialName("boss")
    data class BossDefeated(override val id: Long, val bossId: String, val xp: Int, val gold: Int, val items: List<String>) : Reward

    @Serializable @SerialName("boss_second")
    data class BossSecondChallenge(override val id: Long, val bossId: String) : Reward

    @Serializable @SerialName("achievement")
    data class AchievementUnlocked(override val id: Long, val achievementId: String, val tier: Int, val gold: Int, val items: List<String> = emptyList(), val shadowId: String? = null) : Reward

    @Serializable @SerialName("day")
    data class DayReport(
        override val id: Long,
        val day: String,
        val done: Int,
        val total: Int,
        val perfect: Boolean,
        val rest: Boolean,
        val streak: Int,
        val bonusXp: Int,
        val penalty: PenaltyInfo? = null,
        val streakSavedBy: String? = null,
        /** Enough missions for the streak, but not all of them. */
        val passed: Boolean = false,
        val streakRestored: Boolean = false,
        val sideMissed: Int = 0,
    ) : Reward

    /** Back after days away: one card for all of them. [xpLost] and [goldLost] are what the first ones cost. */
    @Serializable @SerialName("welcome_back")
    data class WelcomeBack(override val id: Long, val days: Int, val xpLost: Int, val goldLost: Int, val bestStreak: Int) : Reward

    @Serializable @SerialName("week")
    data class WeekReport(
        override val id: Long,
        val weekStart: String,
        val daysKept: Int,
        val perfectDays: Int,
        val restDays: Int,
        val days: Int,
        val previousKept: Int? = null,
        val best: String? = null,
        val bestRate: Double = 0.0,
        val worst: String? = null,
        val worstRate: Double = 0.0,
        val bossId: String? = null,
        val bossDefeated: Boolean = false,
        val weekly: List<WeekLine> = emptyList(),
        val squad: SquadGain = SquadGain(),
    ) : Reward

    @Serializable @SerialName("month")
    data class MonthReport(
        override val id: Long,
        val month: String,
        val daysKept: Int,
        val perfectDays: Int,
        val restDays: Int,
        val days: Int,
        val bestRun: Int,
        val quests: Int,
        val bosses: Int,
        val focusMin: Int,
        val gold: Int,
        val levels: Int,
        val echoes: Int,
        val attrGain: Attributes,
    ) : Reward

    @Serializable @SerialName("streak")
    data class StreakMilestone(override val id: Long, val days: Int, val gold: Int, val items: List<String>) : Reward

    @Serializable @SerialName("chest")
    data class ChestOpened(override val id: Long, val gold: Int, val xp: Int, val itemId: String?) : Reward

    /** Features that just opened with the level (one card for all of them). */
    @Serializable @SerialName("unlocked")
    data class Unlocked(override val id: Long, val features: List<Feature>) : Reward

    /** Small, non-blocking notice shown as a snackbar. */
    @Serializable @SerialName("toast")
    data class Toast(override val id: Long, val kind: ToastKind, val arg: String = "") : Reward
}

@Serializable
enum class ToastKind {
    LEVEL_UP, ITEM_FOUND, PENALTY_CLEARED, FOCUS_DONE, FOCUS_LOST, BOSS_ESCAPED, PORTAL_ESCAPED,
    PORTAL_CLEARED, SHADOW_UPGRADED, PASSIVE_FIRED, BUFF_ACTIVE, BOSS_HIT, BOSS_REVIVED, WEEK_GOAL, ACHIEVEMENT, LOAD_UP, LOAD_DOWN,
    /** arg "shadowId:xp:gold": what a redemption echo gave back. */
    REDEEMED,
    /** Pair quests, arg "partner:xp:gold" (the bonus, the cut or the loss); the others carry the partner's name. */
    PAIR_BOTH, PAIR_BOTH_CAPPED, PAIR_CUT, PAIR_UNKNOWN, PAIR_MISSED, PAIR_CUT_GRACE, PAIR_MISSED_GRACE,
    /** arg "name:sequence": broken but on hold, and brought back. */
    PAIR_STREAK_HELD, PAIR_STREAK_BACK,
    /** arg: the [CoreSkin] name. */
    CORE_SKIN,
    /** arg: the partner's name; the pair now waits for someone to join again. */
    PAIR_PARTNER_LEFT,
    /** A pair cycle that fell in a pause, this player's or the partner's (arg: the partner's name): nothing lost. */
    PAIR_PAUSED_SELF, PAIR_PAUSED_PARTNER,
}

@Serializable
data class StreakRecovery(val streak: Int, val day: String)

/** How often a mission was kept: lifetime and for the running week. */
@Serializable
data class MissionStat(val done: Int = 0, val total: Int = 0) {
    val rate: Double get() = if (total == 0) 0.0 else done.toDouble() / total
    fun add(success: Boolean) = MissionStat(done + if (success) 1 else 0, total + 1)
}

/**
 * A mission's progression: [level] steps of its increase, and the keeps ([wins]) and misses ([losses]) since the last change.
 * [held]: the player keeps it where it is (it can still ease off after misses). [eased]: lowered by hand, not again until it grows.
 */
@Serializable
data class Adapt(val level: Int = 0, val wins: Int = 0, val losses: Int = 0, val held: Boolean = false, val eased: Boolean = false)

@Serializable
data class GameState(
    val version: Int = 1,
    val onboarded: Boolean = false,
    val player: Player = Player(),
    val day: String = "",
    val quests: List<Quest> = emptyList(),
    val sideQuests: List<SideQuest> = emptyList(),
    /** Missions' own reminders, by definition, so one set once holds every day the mission comes up. */
    val reminders: Map<String, MissionReminder> = emptyMap(),
    /** Reminders for today only, by definition: they stand in for the everyday one today and go at midnight. */
    val todayReminders: Map<String, MissionReminder> = emptyMap(),
    /** Reminders put off from their notification, by quest or side quest id, until this time; cleared each day. */
    val snoozes: Map<String, Long> = emptyMap(),
    val customDefs: List<QuestDef> = emptyList(),
    val disabledDefIds: Set<String> = emptySet(),
    /** Optional built-in missions the player switched on (they start off). */
    val enabledDefIds: Set<String> = emptySet(),
    /** The current (or last) pause, first and last day inclusive (ISO dates). */
    val pauseFrom: String? = null,
    val pauseUntil: String? = null,
    /** Days spent paused, for the yearly allowance. */
    val pausedDays: List<String> = emptyList(),
    /** The last day the player opened the app or acted on a notification or widget (see Away.kt). */
    val lastSeen: String? = null,
    /** Where the counters stood when this month began, for the monthly report. */
    val monthStart: MonthStart? = null,
    val penalty: Penalty = Penalty(),
    val boss: BossState? = null,
    val bossHistory: List<String> = emptyList(),
    /** The last seasonal boss and the week it came, so one season's window never brings it twice. */
    val seasonalBoss: String = "",
    val seasonalWeek: String = "",
    /** Per-install random seed, so weekly bosses, shop offers and drawn missions differ between players. */
    val seed: Long = 0,
    val portal: PortalState? = null,
    val portalDay: String = "",
    val portalsToday: Int = 0,
    val portalRollHour: String = "",
    val shadows: List<OwnedShadow> = emptyList(),
    val squad: List<String> = emptyList(),
    /** The day each squad member joined: it stays until the next one (see [squadLocked]). */
    val squadSince: Map<String, String> = emptyMap(),
    val inventory: Map<String, Int> = emptyMap(),
    val buffs: List<Buff> = emptyList(),
    val shop: ShopState = ShopState(),
    val focus: FocusSession? = null,
    val run: RunSession? = null,
    val settings: Settings = Settings(),
    val counters: Map<StatKey, Long> = emptyMap(),
    val achievements: Map<String, Int> = emptyMap(),
    val records: Map<String, QuestRecord> = emptyMap(),
    val timers: Map<String, MissionTimer> = emptyMap(),
    val dayLog: List<DayLog> = emptyList(),
    val daily: DailyFlags = DailyFlags(),
    /** What the day before handed out (swapped-away ones too): today's draw and swaps make it less likely. */
    val recentDefIds: Set<String> = emptySet(),
    /** Rest days used in [restWeek]. */
    val restWeek: String = "",
    val restUsed: Int = 0,
    /** A streak lost yesterday that a perfect [StreakRecovery.day] brings back. */
    val recovery: StreakRecovery? = null,
    /** The week the streak was last saved (echo, shield or comeback): one save a week. */
    val recoveryWeek: String = "",
    val missionStats: Map<String, MissionStat> = emptyMap(),
    /** Each mission's recent days: epoch day, positive when kept and negative when missed (newest last). */
    val missionDays: Map<String, List<Long>> = emptyMap(),
    val weekStats: Map<String, MissionStat> = emptyMap(),
    /** Week [weekStats] and the weekly report refer to. */
    val statsWeek: String = "",
    val lastWeekKept: Int? = null,
    val adapt: Map<String, Adapt> = emptyMap(),
    /** This week's tally of each "N times a week" mission, by definition id. */
    val weekly: Map<String, WeekTally> = emptyMap(),
    /** Each weekly mission's past weeks (oldest first), for its chart. */
    val weeklyHistory: Map<String, List<WeekMark>> = emptyMap(),
    val load: MissionLoad = MissionLoad(),
    /** Whether the phone lets the app read screen time (usage access); limits aren't drawn without it. */
    val screenMeasurable: Boolean = true,
    /** Whether the app may draw over other apps: without it nothing can be blocked, so a penalty cuts rewards instead. */
    val overlayAllowed: Boolean = true,
    /** What the squad brought this week (for the weekly report) and since always. */
    val squadWeek: SquadGain = SquadGain(),
    val squadTotal: SquadGain = SquadGain(),
    /** A fixed mission done on only some days last week, offered as "N times a week". */
    val weeklyHint: WeeklyHint? = null,
    val weeklyHintsDismissed: Set<String> = emptySet(),
    /** Echoes gained since the Echoes tab was last seen: true = first copy, false = an extra copy. */
    val newEchoes: Map<String, Boolean> = emptyMap(),
    /** Echoes the player starred: listed first in the collection. */
    val favoriteEchoes: Set<String> = emptySet(),
    /** Items gained since the inventory was last seen. */
    val newItems: Set<String> = emptySet(),
    /** Guides already shown automatically. */
    val seenGuides: Set<String> = emptySet(),
    val passiveCooldowns: Map<Passive, Long> = emptyMap(),
    val doubleXpNext: Boolean = false,
    val rewards: List<Reward> = emptyList(),
    /** Small notices already shown. Kept so a snackbar hidden by a sheet or dialog is never lost. */
    val noticeHistory: List<Reward.Toast> = emptyList(),
    val unreadNotices: Set<Long> = emptySet(),
    val nextId: Long = 1,
    /** Missions done with someone else (see Pairs.kt). */
    val pairs: List<PairQuest> = emptyList(),
    val pairSync: PairSyncState = PairSyncState(),
    /** Best recurring pair sequence and the partner with whom it was reached. */
    val bestPairStreak: Int = 0,
    val bestPairPartner: String = "",
    /** Players from before level unlocks keep every feature open (see Unlocks.kt). */
    val unlockAll: Boolean = false,
    /** Features whose opening was already announced. */
    val announced: Set<Feature> = emptySet(),
    val starterClaimed: Set<StarterTask> = emptySet(),
    /** Accessories won from seasonal bosses. */
    val coreSkins: Set<CoreSkin> = emptySet(),
    /** CoreQuest+ bought (kept in sync with Google Play; see system/PlusBilling). */
    val plus: Boolean = false,
    /** CoreQuest+: up to [PlusRules.SQUAD_SLOTS] saved echo squads (empty list = empty slot). */
    val savedSquads: List<List<String>> = emptyList(),
) {
    fun owned(id: String) = shadows.firstOrNull { it.id == id }
    fun count(key: StatKey) = counters[key] ?: 0L
    fun items(id: String) = inventory[id] ?: 0
    val dailyQuests get() = quests.filter { it.origin == QuestOrigin.DAILY }
    val extraQuests get() = quests.filter { it.origin == QuestOrigin.EXTRA }
    val weeklyQuests get() = quests.filter { it.origin == QuestOrigin.WEEKLY }

    /** Every open quest of any origin, so progress sources (focus, GPS) can credit them all. */
    val allQuests: List<Quest>
        get() = quests + penalty.quests + boss?.takeIf { !it.defeated }?.challenges().orEmpty() + listOfNotNull(portal?.quest) + pairQuests()
}
