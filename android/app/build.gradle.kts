plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("dev.fflutter.flutter-gradle-plugin")
}

android {
    namespace = "com.cooltype.cool_type"
    compileSdk = flutter.compileSdkVersion
    ndkVersion = flutter.ndkVersion

    defaultConfig {
        applicationId = "com.cooltype.cool_type"
        minSdk = flutter.minSdkVersion
        targetSdk = flutter.targetSdkVersion
        versionCode = flutterVersionCode.toInteger()
        versionName = flutterVersionName
    }

    buildTypes {
        release {
            signingConfig = signingConfigs.getByName("debug")
        }
    }
}

flutter {
    source = ".."
}

dependencies {
    implementation("androidx.core:core-ktx:1.12.0")
}
