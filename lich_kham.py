def make_visits():
    return [("BS101", "08:00", "BN2001"), ("BS101", "09:30", "BN2005"), ("BS104", "08:30", "BN2002"),
            ("BS104", "10:00", "BN2006"), ("BS104", "14:00", "BN2009"), ("BS108", "07:30", "BN2003"),
            ("BS112", "08:00", "BN2004"), ("BS112", "13:30", "BN2008")]


def check_time(text):
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


def check_doctor(code):
    c = code.strip().upper()
    if not (len(c) == 5 and c[:2] == "BS" and c.isascii() and c[2:].isdigit()):
        raise ValueError("Mã bác sĩ phải có dạng BS và 3 chữ số")
    return c


def check_patient(code):
    c = code.strip().upper()
    if not (len(c) == 6 and c[:2] == "BN" and c.isascii() and c[2:].isdigit()):
        raise ValueError("Mã bệnh nhân phải có dạng BN và 4 chữ số")
    return c


def first_position(visits, doctor):
    lo, hi = 0, len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] < doctor:
            lo = mid + 1
        else:
            hi = mid
    return lo


def after_last(visits, doctor):
    lo, hi = 0, len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] <= doctor:
            lo = mid + 1
        else:
            hi = mid
    return lo


def visits_of(visits, doctor):
    start = first_position(visits, doctor)
    return start, visits[start:after_last(visits, doctor)]


def add_visit(visits, doctor, time_text, patient):
    doctor = check_doctor(doctor)
    time = check_time(time_text)
    patient = check_patient(patient)
    lo, end = first_position(visits, doctor), after_last(visits, doctor)
    hi = end
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][1] < time:
            lo = mid + 1
        else:
            hi = mid
    if lo < end and visits[lo][1] == time:
        raise ValueError(f"Bác sĩ {doctor} đã có lịch lúc {time}")
    visits.insert(lo, (doctor, time, patient))
    return lo
