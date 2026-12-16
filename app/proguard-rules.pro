# Keep the methods the game page calls through the JavaScript bridge.
-keepclassmembers class com.ratattack.game.Haptics {
    @android.webkit.JavascriptInterface <methods>;
}
