package com.lifup.app

import com.lifup.app.domain.markPairsRestored
import android.app.Application
import com.lifup.app.data.GameStore
import com.lifup.app.data.LegacyImport
import com.lifup.app.domain.Content
import com.lifup.app.system.AutoWorker
import com.lifup.app.system.Notifications
import com.lifup.app.system.SystemSync
import com.lifup.app.widget.Widgets
import java.io.File

class LifUpApp : Application() {
    lateinit var store: GameStore
        private set

    override fun onCreate() {
        super.onCreate()
        com.lifup.app.system.CrashLog.install(this)
        val content = Content.load { name -> assets.open("content/$name").bufferedReader().use { it.readText() } }
        val file = File(filesDir, "state.json")
        // First launch over the old React Native app: carry its progress over automatically.
        val migrated = if (!file.exists()) {
            LegacyImport.readAsyncStorage(this)?.let { LegacyImport.decodeBackup(it) }?.let { LegacyImport.toState(it, content) }
        } else null
        store = GameStore(content, file, migrated)
        // Set before anything dispatches: the first dispatch after midnight closes the day.
        store.onEngineError = { e ->
            // Once per launch: the save is untouched, and the prompt offers to send the report.
            if (com.lifup.app.ui.CrashUi.report == null) {
                com.lifup.app.system.CrashLog.record(this, e)
                com.lifup.app.ui.CrashUi.report = com.lifup.app.system.CrashLog.read(this)
            }
        }
        // Android restores the save but never this file: without it, the save may come from another install.
        val home = File(noBackupFilesDir, "home")
        store.catchUp = { s ->
            val closing = com.lifup.app.system.AutoTracker.closing(this, s)
            if (home.exists()) closing else ({ markPairsRestored(); closing?.invoke(this) })
        }
        store.addListener { _, _ -> if (!home.exists()) home.createNewFile() }
        Notifications.createChannels(this)
        SystemSync.onApply(Widgets::refresh)
        SystemSync.install(this, store)
        // Portals now roll on the hourly alarm; drop the old periodic job from earlier installs.
        androidx.work.WorkManager.getInstance(this).cancelUniqueWork("portal-roll")
        AutoWorker.schedule(this)
        com.lifup.app.system.PairService.install(this, store)
        // Asks Google Play what's owned (Play build only), so CoreQuest+ follows a refund or a new phone.
        com.lifup.app.system.PlusBilling.start(this)
        store.fire()
    }

    companion object {
        lateinit var instance: LifUpApp
            private set
        val store get() = instance.store
    }

    init {
        instance = this
    }
}
