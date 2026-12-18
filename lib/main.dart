import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  // Lock to portrait for typewriter experience
  SystemChrome.setPreferredOrientations([DeviceOrientation.portraitUp]);
  runApp(const CoolTypeApp());
}

class CoolTypeApp extends StatelessWidget {
  const CoolTypeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Cool Type',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF0A0A0A),
          brightness: Brightness.light,
        ),
        fontFamily: 'CourierPrime',
      ),
      darkTheme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF0A0A0A),
          brightness: Brightness.dark,
        ),
        fontFamily: 'CourierPrime',
      ),
      themeMode: ThemeMode.system,
      home: const EditorScreen(),
    );
  }
}

class EditorScreen extends StatelessWidget {
  const EditorScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: Text(
            'Cool Type\nEditor Placeholder',
            textAlign: TextAlign.center,
            style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                  fontFamily: 'CourierPrime',
                ),
          ),
        ),
      ),
    );
  }
}
