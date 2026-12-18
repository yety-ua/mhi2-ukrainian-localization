import json
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('resource_audit', ROOT / 'tools/audit_resources.py')
resource_audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resource_audit)


class ResourceTests(unittest.TestCase):
    def test_released_tables_preserve_a4_target_structure(self):
        report = resource_audit.audit()
        self.assertEqual(report, json.loads((ROOT / 'docs/resource-audit.json').read_text()))
        self.assertEqual(report['modules'], 22)
        self.assertEqual(report['nonempty_stock_counterpart_slots'], 15400)
        self.assertEqual(report['errors'], [])
        self.assertTrue(all(row['tokens_already_in_target_source'] for row in report['model_token_audit']))

    def test_only_arabic_slot_and_crc_change_in_visible_language_record(self):
        target = resource_audit.PACKAGE / 'target'
        original = bytes.fromhex((target / '2d00.original.hex').read_text())
        localized = bytes.fromhex((target / '2d00.uk.hex').read_text())
        self.assertEqual(original[0], 19)
        self.assertEqual(original[109:115], b'ar_SA\x01')
        self.assertEqual(localized[:-2], original[:109] + b'uk_UA' + original[114:-2])

    def test_reviewed_speech_and_ui_slots(self):
        import zipfile
        with zipfile.ZipFile(resource_audit.PACKAGE / 'payload/lang_data.zip') as archive:
            def table(module, locale='uk_UA'):
                path = f'resources/HMI{module}EvoHigh/strings_{locale}.data'
                return resource_audit.unpack(archive.read(path))[0]

            reviewed = {'Speech': [40, 357, 359, 693, 698, 699, 847, 861, 863, 864, 865, 867, 881, 1243, 1261, 1262, 1277, 1282, 1313, 1662, 1670, 1674, 1677, 1695, 1734, 1738, 1831, 1854, 1881, 1883, 1937, 1938, 1952, 1964, 2114, 2268, 2358, 2425, 2457, 2502, 3060, 3061, 3062, 3063, 3064, 3065, 3066, 3067, 3068, 3069, 3096, 3119, 3137, 3142, 3762, 3989, 3993, 3999, 4019, 4023, 4027], 'System': [574, 652, 655, 667, 975, 1007, 1019, 1022, 1469, 1470, 1479, 1480, 1592, 1724, 1742, 1849, 1855, 2054, 2143, 2257, 2260, 3224, 3231, 3418, 3423, 3448, 3453, 3485, 3487, 3543, 3793, 3806]}
            for module, slots in reviewed.items():
                uk, en = table(module), table(module, 'en_GB')
                for i in slots:
                    self.assertEqual(uk[i], en[i], (module, i))
            self.assertEqual(table('System')[1752:1754], ['Медіа: вибране активного джерела', 'Радіо: вибране'])
            self.assertEqual(table('Tone')[302], table('Tone')[312])
            self.assertEqual(table('Tone')[302], 'Об’ємний звук')
            self.assertEqual(table('Tone')[478], 'вимк.\u00a0\u00a0')  # Surround dial, left endpoint
            self.assertEqual(table('Tone')[488], '\u00a0\u00a0макс')  # Surround dial, right endpoint
            self.assertEqual(table('Car')[1313], 'Вимк.')

    def test_connectivity_statuses_are_ukrainian(self):
        import zipfile
        with zipfile.ZipFile(ROOT / 'sd-card/mod/uk-localization/payload/lang_data.zip') as archive:
            strings, _ = resource_audit.unpack(archive.read('resources/HMIConnectivityEvoHigh/strings_uk_UA.data'))
        self.assertEqual(strings[586:593], ['Видимий', 'Невидимий', 'Вимкнено', 'Точка доступу', 'Режим модема', 'Без мережі', 'У мережі'])
        self.assertEqual(strings[888], 'Wi-Fi')
        self.assertEqual(strings[954], 'Wi-Fi')
