plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// Release signing comes from environment variables (set by the GitHub workflow
// from repository secrets). If they are missing, release builds fall back to
// the debug key so the project still builds.
val keystorePath: String? = System.getenv("RAT_KEYSTORE_PATH")
val hasReleaseKey = !keystorePath.isNullOrBlank() && file(keystorePath).exists()

android {
    namespace = "com.ratattack.game"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.ratattack.game"
        minSdk = 24
        targetSdk = 35
        versionCode = (System.getenv("RAT_VERSION_CODE") ?: "1").toInt()
        versionName = System.getenv("RAT_VERSION_NAME") ?: "1.0"
    }

    signingConfigs {
        if (hasReleaseKey) {
            create("release") {
                storeFile = file(keystorePath!!)
                storePassword = System.getenv("RAT_KEYSTORE_PASSWORD")
                keyAlias = System.getenv("RAT_KEY_ALIAS")
                keyPassword = System.getenv("RAT_KEY_PASSWORD")
            }
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro")
            signingConfig = if (hasReleaseKey) signingConfigs.getByName("release") else signingConfigs.getByName("debug")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    androidResources {
        noCompress += "html"
    }
}

dependencies {
    implementation("androidx.webkit:webkit:1.12.1")
}
