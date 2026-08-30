import unittest
from src.monerorequest.cron_validation import CronValidation

class TestCronValidation(unittest.TestCase):
    def test_valid_amount_of_arguments(self):
        invalid_cron = CronValidation('')
        invalid_cron.valid()
        self.assertEqual(invalid_cron.errors, ['invalid minutes', 'invalid hours', 'invalid day', 'invalid month', 'invalid day of the week'])
        self.assertEqual(invalid_cron.valid(), False)

    def test_valid_minutes(self):
        with self.subTest(i=0):
            self.assertEqual(CronValidation('* * * * *').valid_minutes(), True)
        for idx in range(59):
            with self.subTest(i=idx+1):
                self.assertEqual(CronValidation(f'{idx} * * * *').valid_minutes(), True)
        with self.subTest(i=61):
            self.assertEqual(CronValidation('a * * * *').valid_minutes(), False)

    def test_valid_hours(self):
        with self.subTest(i=0):
            self.assertEqual(CronValidation('* * * * *').valid_hours(), True)
        for idx in range(23):
            with self.subTest(i=idx+1):
                self.assertEqual(CronValidation(f'* {idx} * * *').valid_hours(), True)
        with self.subTest(i=25):
            self.assertEqual(CronValidation('* a * * *').valid_hours(), False)

    def test_valid_days(self):
        with self.subTest(i=0):
            self.assertEqual(CronValidation('* * * * *').valid_days(), True)
        for idx in range(1, 31):
            with self.subTest(i=idx+1):
                self.assertEqual(CronValidation(f'* * {idx} * *').valid_days(), True)
        with self.subTest(i=33):
            for special in CronValidation.day_special:
                self.assertEqual(CronValidation(f'* * {special} * *').valid_days(), True)
        with self.subTest(i=34):
            self.assertEqual(CronValidation('* * a * *').valid_days(), False)

    def test_valid_months(self):
        with self.subTest(i=0):
            self.assertEqual(CronValidation('* * * * *').valid_months(), True)
        for idx in range(1, 12):
            with self.subTest(i=idx+1):
                self.assertEqual(CronValidation(f'* * * {idx} *').valid_months(), True)
        for idx, month in enumerate(CronValidation.month_codes):
            with self.subTest(i=idx+13):
                self.assertEqual(CronValidation(f'* * * {month} *').valid_months(), True)
        with self.subTest(i=14):
            self.assertEqual(CronValidation('* * * a *').valid_months(), False)

    def test_valid_dow(self):
        with self.subTest(i=0):
            self.assertEqual(CronValidation('* * * * *').valid_dow(), True)
        for idx in range(0, 7):
            with self.subTest(i=idx+1):
                self.assertEqual(CronValidation(f'* * * * {idx}').valid_dow(), True)
        for idx, dow in enumerate(CronValidation.dow_codes):
            with self.subTest(i=idx+9):
                self.assertEqual(CronValidation(f'* * * * {dow}').valid_dow(), True)
        with self.subTest(i=14):
            self.assertEqual(CronValidation('* * * * a').valid_dow(), False)

    def test_too_many_fields(self):
        for idx, schedule in enumerate(['0 0 * * * *', '0 0 * * * mon extra']):
            with self.subTest(i=idx):
                self.assertEqual(CronValidation(schedule).valid(), False)

    def test_valid_steps(self):
        for idx, schedule in enumerate(['*/5 * * * *', '0 */2 * * *', '10-30/5 * * * *']):
            with self.subTest(i=idx):
                self.assertEqual(CronValidation(schedule).valid(), True)
        for idx, schedule in enumerate(['*/0 * * * *', '*/a * * * *', '*/-5 * * * *']):
            with self.subTest(i=idx+3):
                self.assertEqual(CronValidation(schedule).valid(), False)

    def test_valid_lists(self):
        for idx, schedule in enumerate(['0,30 * * * *', '0 8,12,18 * * *', '* * * jan,jul *', '* * * * mon,wed,fri']):
            with self.subTest(i=idx):
                self.assertEqual(CronValidation(schedule).valid(), True)
        for idx, schedule in enumerate(['0,99 * * * *', '0,a * * * *', '0, * * * *']):
            with self.subTest(i=idx+4):
                self.assertEqual(CronValidation(schedule).valid(), False)

    def test_valid_ranges(self):
        for idx, schedule in enumerate(['0-10 * * * *', '* 9-17 * * *', '* * * * mon-fri', '* * * jan-jun *']):
            with self.subTest(i=idx):
                self.assertEqual(CronValidation(schedule).valid(), True)
        for idx, schedule in enumerate(['5-1 * * * *', '0-99 * * * *', '5- * * * *', '-5 * * * *', '* * * * fri-mon']):
            with self.subTest(i=idx+4):
                self.assertEqual(CronValidation(schedule).valid(), False)
