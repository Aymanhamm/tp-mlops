import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:app_fraude/main.dart';

void main() {
  testWidgets('le formulaire demarre avec le dossier de Mme Benali', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: EcranVerification()));

    expect(find.text('1800'), findsOneWidget);
    expect(find.text('30'), findsOneWidget);
    expect(find.text('Verifier'), findsOneWidget);
    // aucun resultat tant qu'on n'a pas clique
    expect(find.textContaining('probabilite'), findsNothing);
  });
}
