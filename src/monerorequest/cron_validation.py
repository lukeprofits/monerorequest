class CronValidation():
    month_codes = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
    dow_codes = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']
    day_special = ['L']
    def __init__(self, schedule):
        self.schedule = schedule
        self.field_count = len(self.schedule.split(' '))
        cron_def = self.parse_cron()
        self.minutes = cron_def.get('minutes', '')
        self.hours = cron_def.get('hours', '')
        self.days = cron_def.get('days', '')
        self.months = cron_def.get('months', '')
        self.dow = cron_def.get('dow', '')
        self.any = '*'
        self.errors = []

    def parse_cron(self):
        time_indexes = ['minutes', 'hours', 'days', 'months', 'dow']
        schedule_args = self.schedule.split(' ')

        sched = {}
        for idx in range(min(len(schedule_args), len(time_indexes))):
            sched[time_indexes[idx]] = schedule_args[idx]

        return sched

    def valid(self):
        self.errors = []

        if self.field_count > 5:
            self.errors.append('too many fields')

        if not self.valid_minutes():
            self.errors.append('invalid minutes')

        if not self.valid_hours():
            self.errors.append('invalid hours')

        if not self.valid_days():
            self.errors.append('invalid day')

        if not self.valid_months():
            self.errors.append('invalid month')

        if not self.valid_dow():
            self.errors.append('invalid day of the week')

        if self.errors:
            return False
        else:
            return True

    def valid_minutes(self):
        return self.valid_field(self.minutes, 0, 59)

    def valid_hours(self):
        return self.valid_field(self.hours, 0, 23)

    def valid_days(self):
        if self.days in self.day_special:
            return True
        return self.valid_field(self.days, 1, 31)

    def valid_months(self):
        return self.valid_field(self.months, 1, 12, self.month_codes)

    def valid_dow(self):
        return self.valid_field(self.dow, 0, 7, self.dow_codes)

    def valid_field(self, field, lower, upper, codes=None):
        if field == self.any:
            return True
        if not field:
            return False
        for component in field.split(','):
            if not self.valid_component(component, lower, upper, codes):
                return False
        return True

    def valid_component(self, component, lower, upper, codes):
        base, slash, step = component.partition('/')
        if slash and not (step.isdigit() and int(step) >= 1):
            return False
        if base == self.any:
            return True
        start, dash, end = base.partition('-')
        if dash:
            start_value = self.component_value(start, codes)
            end_value = self.component_value(end, codes)
            if start_value is None or end_value is None:
                return False
            return lower <= start_value <= end_value <= upper
        value = self.component_value(base, codes)
        return value is not None and lower <= value <= upper

    def component_value(self, text, codes):
        if text.isdigit():
            return int(text)
        if codes and text.lower() in codes:
            return codes.index(text.lower()) + 1
        return None
