Create a concise `CLAUDE.md` file in the root of this repo with these exact hard rules:

# Cool Type — Project Rules
- App Name: `Cool Type` | Package ID: `com.cooltype.cool_type` | Platform: Android only (Flutter).
- Environment: Flutter and Android SDK are NOT installed locally. All Flutter/Gradle builds run via GitHub Actions (`.github/workflows/build.yml`).
- Never run `flutter create`, `flutter pub get`, `flutter analyze`, `flutter test`, or `flutter build` locally. Local `python3`, `curl`, `git`, and `gh` commands are allowed.
- Play Store Compliance: Target Android 16 (`compileSdk = 36`, `targetSdk = 36`, `minSdk = 24`), mandatory edge-to-edge (`enableEdgeToEdge()`), 16 KB page-size alignment, R8 shrinking enabled, and strictly zero unnecessary permissions (no `INTERNET` permission).
- Code Quality: Use `PopScope` (never `WillPopScope`), avoid deprecated `withOpacity()` (use `withValues(alpha: ...)`), and verify every Dart import, constructor, and asset path manually before finishing a turn.
- Security: Never read, print, or commit `android/key.properties` or `*.jks` files.

