package com.ratattack.game

import android.content.Context
import android.os.Build
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import android.webkit.JavascriptInterface

/** Vibration for the game: the page calls AndroidHaptic.buzz("light" | "medium" | "heavy" | "success"). */
class Haptics(context: Context) {
    private val vibrator: Vibrator? =
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            (context.getSystemService(Context.VIBRATOR_MANAGER_SERVICE) as? VibratorManager)?.defaultVibrator
        } else {
            @Suppress("DEPRECATION")
            context.getSystemService(Context.VIBRATOR_SERVICE) as? Vibrator
        }

    @JavascriptInterface
    fun buzz(kind: String) {
        val v = vibrator ?: return
        if (!v.hasVibrator()) return
        val (ms, amp) = when (kind) {
            "light" -> 12L to 60
            "medium" -> 22L to 140
            "heavy" -> 45L to 255
            "success" -> 30L to 180
            else -> 18L to 120
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            v.vibrate(VibrationEffect.createOneShot(ms, if (v.hasAmplitudeControl()) amp else VibrationEffect.DEFAULT_AMPLITUDE))
        } else {
            @Suppress("DEPRECATION")
            v.vibrate(ms)
        }
    }
}
