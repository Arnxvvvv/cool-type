// Settings feature: sound packs, fonts, theme
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class SettingsScreen extends StatelessWidget {
  const SettingsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Settings')),
      body: const Center(child: Text('Settings Placeholder')),
    );
  }
}

class SettingsRepository {
  static const _soundPackKey = 'sound_pack';
  static const _fontKey = 'font_family';

  final SharedPreferences _prefs;

  SettingsRepository(this._prefs);

  String get soundPack => _prefs.getString(_soundPackKey) ?? 'classic';
  String get fontFamily => _prefs.getString(_fontKey) ?? 'CourierPrime';

  Future<void> setSoundPack(String pack) => _prefs.setString(_soundPackKey, pack);
  Future<void> setFontFamily(String font) => _prefs.setString(_fontKey, font);
}
