import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:medtrack/main.dart';

void main() {
  testWidgets('MedtrackApp smoke test and navigation', (WidgetTester tester) async {
    await tester.pumpWidget(
      const ProviderScope(
        child: MedtrackApp(),
      ),
    );

    // Initial render shows Medtrack splash
    expect(find.byType(MedtrackApp), findsOneWidget);

    // Fast-forward through splash timer (2300ms)
    await tester.pump(const Duration(milliseconds: 2500));
    await tester.pumpAndSettle();

    // Reached language selection screen
    expect(find.text('Choose your language'), findsOneWidget);
  });
}
