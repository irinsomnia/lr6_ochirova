# Общее задание
#import os

#S1_ocirova = os.environ["S1_ocirova"]
#print(S1_ocirova)

#import os

#S2_ocirova = os.environ["S2_ocirova"]
#print(S2_ocirova)

#import os

#S3_ocirova = os.environ["S3_ocirova"]
#print(S3_ocirova)


#  задание вариант 1
#from sympy import *

#k, T, C, L = symbols("k C T L")
# линейный способ
#C_ost = 20000  # сумма изменена на 1000000
#Am_lst = []
#C_ost_lst = []
#for i in range(6):  # Диапазон изменён на 15
#    Am = (C - L) / T
#    C_ost -= Am.subs(
#        {C: 20000, T: 6, L: 0}
#    )  # Диапазон изменён на 15, сумма изменена на 1000000
#    Am_lst.append(
#        round(Am.subs({C: 20000, T: 6, L: 0}), 2)
#    )  # Диапозон изменён на 15, сумма изменена на 1000000
#    C_ost_lst.append(round(C_ost, 2))

#print("Am_lst:", Am_lst)
#print("C_ost_lst:", C_ost_lst)

# способ уменьшаемого остатка
#Aj = 0
#C_ost = 20000  # сумма изменена на 1000000
#Am_lst_2 = []
#C_ost_lst_2 = []
#for i in range(6):  # Диапазон изменён на 15
#    Am = k * 1 / T * (C - Aj)
#    C_ost -= Am.subs(
#        {C: 20000, T: 6, L: 0, k: 2}
#    )  # Диапазон изменён на 15, сумма изменена на 1000000
#    Am_lst_2.append(
#        round(Am.subs({C: 20000, T: 6, L: 0, k: 2}), 2)
#    )  # Диапозон изменён на 15, сумма изменена на 1000000
#    Aj += Am
#    C_ost_lst_2.append(round(C_ost, 2))

#print("Am_lst_2:", Am_lst_2)
#print("C_ost_lst_2:", C_ost_lst_2)


# Контейнер табличного вывода
#import pandas as pd

#Y = range(1, 7)  # Диапазон изменён на 16
#table1 = list(zip(Y, C_ost_lst, Am_lst))
#table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
#tfame = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
#tfame2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])

#print(tfame)
#print(tfame2)

# Контейнер визуализации
#import numpy as np
#import matplotlib.pyplot as plt

#plt.plot(
#    tfame["Y"], tfame["C_ost_lst"], label="Am"
#)  # 1 вопрос: что это за строчка? Ответ: это строчка, которая создаёт график
#plt.savefig("chart7.png")
#plt.figure()
#plt.plot(tfame2["Y"], tfame2["C_ost_lst_2"], label="Am_2")
#plt.savefig("chart8.png")

#plt.figure()
#vals = Am_lst
#labels = [
#    str(x) for x in range(1, 7)
#]  # 2 вопрос: что значит эта строчка Ответ: эта строчка создаёт список строк от 1 до 15
#explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
#fig, ax = plt.subplots()
#ax.pie(
#    vals,
#    labels=labels,
#    autopct="%1.1f%%",
#    shadow=True,
#    explode=explode,
#    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
#    rotatelabels=True,
#)
#ax.axis("equal")
#plt.savefig("chart9.png")

#plt.figure()
#vals = Am_lst_2
#labels = [str(x) for x in range(1, 7)]
#explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
#fig, ax = plt.subplots()
#ax.pie(
#    vals,
#    labels=labels,
#    autopct="%1.1f%%",
#    shadow=True,
#    explode=explode,
#    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
#    rotatelabels=True,
#)
#ax.axis("equal")
#plt.savefig("chart10.png")

#plt.figure()
#table1 = list(zip(Y, Am_lst))
#table2 = list(zip(Y, Am_lst_2))
#tfame = pd.DataFrame(table1, columns=["Y", "Am_lst"])
#tfame2 = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
#plt.bar(
#    tfame["Y"], tfame["Am_lst"]
#)  # 3 вопрос: для чего эта строчка  Ответ: эта строчка создаёт столбчатую диаграмму
#plt.savefig("chart11.jpeg")
#plt.figure()
#plt.bar(tfame2["Y"], tfame2["Am_lst_2"])
#plt.savefig("chart12.png")
#plt.figure()


#индивидуальное задание
# КОНТЕЙНЕР 1: РАСЧЁТ

import json
import hashlib
import time
from datetime import datetime
from typing import Dict, List, Tuple
class MemoryIsolationMonitor:
    def __init__(self, vm_name: str, allocated_memory_range: Tuple[int, int]):
        self.vm_name = vm_name
        self.allocated_start, self.allocated_end = allocated_memory_range
        self.access_log = []
        self.violations = []
        self.isolation_policies = {
            "nx_bit_enabled": True,
            "iommu_isolation": True,
            "ept_npt_forced": True,
            "privileged_instruction_filter": True
        }
    def check_memory_access(self, address: int, access_type: str, process_name: str = "unknown") -> Dict:
        timestamp = datetime.now().isoformat()
        is_legitimate = self.allocated_start <= address <= self.allocated_end
        if access_type == "execute" and self.isolation_policies["nx_bit_enabled"]:
            if not is_legitimate:
                is_legitimate = False
                self._log_violation(address, access_type, process_name, "NX-бит: выполнение кода вне выделенного пространства")
        if access_type == "privileged_instruction" and self.isolation_policies["privileged_instruction_filter"]:
            is_legitimate = False
            self._log_violation(address, access_type, process_name, "Привилегированная инструкция заблокирована (in/out/vmcall)")
        access_record = {
            "timestamp": timestamp,
            "address": address,
            "access_type": access_type,
            "process": process_name,
            "is_legitimate": is_legitimate,
            "within_allocated_range": self.allocated_start <= address <= self.allocated_end
        }
        self.access_log.append(access_record)
        return access_record

    def _log_violation(self, address: int, access_type: str, process_name: str, reason: str):
        violation = {
            "timestamp": datetime.now().isoformat(),
            "vm": self.vm_name,
            "address": address,
            "access_type": access_type,
            "process": process_name,
            "reason": reason,
            "severity": "ВЫСОКИЙ" if access_type == "execute" else "СРЕДНИЙ"
        }
        self.violations.append(violation)
    def verify_integrity(self, code_section_hash: str, expected_hash: str) -> bool:
        return code_section_hash == expected_hash
    def get_statistics(self) -> Dict:
        total_accesses = len(self.access_log)
        total_violations = len(self.violations)
        legitimate_accesses = sum(1 for a in self.access_log if a["is_legitimate"])
        return {
            "vm_name": self.vm_name,
            "allocated_memory_range": f"0x{self.allocated_start:X} - 0x{self.allocated_end:X}",
            "total_access_attempts": total_accesses,
            "legitimate_accesses": legitimate_accesses,
            "violations_count": total_violations,
            "violation_rate": (total_violations / total_accesses * 100) if total_accesses > 0 else 0,
            "policies_active": self.isolation_policies,
            "last_violations": self.violations[-3:] if self.violations else []
        }
    def apply_new_policy(self, policy_name: str, value: bool):
        if policy_name in self.isolation_policies:
            self.isolation_policies[policy_name] = value
            return True
        return False

# КОНТЕЙНЕР 2: ТАБЛИЧНОЕ ПРЕДСТАВЛЕНИЕ

class TablePresenter:
    def __init__(self, monitor: MemoryIsolationMonitor):
        self.monitor = monitor
    def display_access_table(self, last_n_records: int = 10):
        records = self.monitor.access_log[-last_n_records:]
        print("\n" + "=" * 100)
        print(f"ТАБЛИЦА ОБРАЩЕНИЙ К ПАМЯТИ (ВМ: {self.monitor.vm_name})")
        print("=" * 100)
        print(f"{'Время':<22} {'Адрес':<12} {'Тип доступа':<18} {'Процесс':<15} {'Статус':<10} {'В диапазоне':<12}")
        print("-" * 100)
        for rec in records:
            status = "РАЗРЕШЁН" if rec["is_legitimate"] else "ЗАБЛОКИРОВАН"
            in_range = "Да" if rec["within_allocated_range"] else "Нет"
            print(f"{rec['timestamp'][:19]:<22} 0x{rec['address']:08X}  {rec['access_type']:<18} {rec['process']:<15} {status:<10} {in_range:<12}")
        print("=" * 100)
    def display_statistics_table(self):
        stats = self.monitor.get_statistics()
        print("\n" + "=" * 80)
        print("СТАТИСТИКА КОНТЕЙНЕРА БЕЗОПАСНОСТИ")
        print("=" * 80)
        data_rows = [
            ("Виртуальная машина", stats["vm_name"]),
            ("Выделенный диапазон памяти", stats["allocated_memory_range"]),
            ("Всего попыток доступа", stats["total_access_attempts"]),
            ("Легитимных обращений", stats["legitimate_accesses"]),
            ("Нарушений безопасности", stats["violations_count"]),
            ("Уровень нарушений (%)", f"{stats['violation_rate']:.2f}%"),
            ("NX-бит (запрет exec из данных)", "Включён" if stats["policies_active"]["nx_bit_enabled"] else "Отключён"),
            ("IOMMU изоляция", "Включена" if stats["policies_active"]["iommu_isolation"] else "Отключена"),
            ("Принудительный EPT/NPT", "Включён" if stats["policies_active"]["ept_npt_forced"] else "Отключён"),
            ("Фильтр привилегированных инструкций", "Включён" if stats["policies_active"]["privileged_instruction_filter"] else "Отключён")
        ]
        for key, value in data_rows:
            print(f"| {key:<40} | {str(value):<35} |")
        print("=" * 80)
        if stats["last_violations"]:
            print("\nПОСЛЕДНИЕ НАРУШЕНИЯ БЕЗОПАСНОСТИ:")
            print("-" * 80)
            for v in stats["last_violations"]:
                print(f"  * {v['timestamp'][:19]} | Адрес: 0x{v['address']:08X} | {v['reason']} | Критичность: {v['severity']}")
            print("=" * 80)
# КОНТЕЙНЕР 3: ВИЗУАЛИЗАЦИЯ
class VisualizationPresenter:
    def __init__(self, monitor: MemoryIsolationMonitor):
        self.monitor = monitor
    def draw_risk_chart(self):
        stats = self.monitor.get_statistics()
        violation_rate = stats["violation_rate"]
        print("\n" + "=" * 80)
        print("УРОВЕНЬ РИСКА НСД К ПАМЯТИ")
        print("=" * 80)
        bar_length = 50
        filled = int(bar_length * violation_rate / 100)
        bar = "#" * filled + "-" * (bar_length - filled)
        if violation_rate < 10:
            risk_level = "НИЗКИЙ"
        elif violation_rate < 30:
            risk_level = "СРЕДНИЙ"
        elif violation_rate < 60:
            risk_level = "ВЫСОКИЙ"
        else:
            risk_level = "КРИТИЧЕСКИЙ"
        print(f"\n  Уровень нарушений: {violation_rate:.2f}%")
        print(f"  Уровень риска:     {risk_level}")
        print(f"  Шкала риска:       [{bar}]")
        print("\n  АКТИВНЫЕ ПОЛИТИКИ БЕЗОПАСНОСТИ:")
        policies = stats["policies_active"]
        for policy, active in policies.items():
            status = "[X]" if active else "[ ]"
            print(f"    {status} {policy.replace('_', ' ').title()}")
    def draw_access_timeline(self):
        accesses = self.monitor.access_log
        if not accesses:
            return
        timeline_data = {}
        for acc in accesses:
            minute = acc["timestamp"][:16]
            if minute not in timeline_data:
                timeline_data[minute] = {"legitimate": 0, "violations": 0}
            if acc["is_legitimate"]:
                timeline_data[minute]["legitimate"] += 1
            else:
                timeline_data[minute]["violations"] += 1
        print("\n" + "=" * 80)
        print("ВРЕМЕННАЯ ШКАЛА АКТИВНОСТИ")
        print("=" * 80)
        for minute, data in list(timeline_data.items())[-10:]:
            total = data["legitimate"] + data["violations"]
            leg_pct = int(data["legitimate"] / total * 30) if total > 0 else 0
            vio_pct = int(data["violations"] / total * 30) if total > 0 else 0
            leg_bar = "+" * leg_pct
            vio_bar = "-" * vio_pct
            print(f"{minute} | {leg_bar}{vio_bar} (Д: {data['legitimate']} | Н: {data['violations']})")
        print("=" * 80)
    def display_security_dashboard(self):
        stats = self.monitor.get_statistics()
        print("\n" + "#" * 20)
        print("ПАНЕЛЬ УПРАВЛЕНИЯ КОНТЕЙНЕРОМ")
        print("#" * 20)
        print(f"\n  Виртуальная машина: {stats['vm_name']}")
        print(f"  Диапазон памяти:    {stats['allocated_memory_range']}")
        if stats["violation_rate"] == 0:
            status_icon = "[G]"
            status_text = "БЕЗОПАСНО"
        elif stats["violation_rate"] < 15:
            status_icon = "[Y]"
            status_text = "ВНИМАНИЕ"
        else:
            status_icon = "[R]"
            status_text = "КРИТИЧЕСКИ"
        print(f"  {status_icon} Статус:          {status_text}")
        print(f"  Нарушений:         {stats['violations_count']} из {stats['total_access_attempts']} ({stats['violation_rate']:.1f}%)")
        risk_percent = min(100, stats["violation_rate"] * 2)
        gauge_length = 20
        gauge_filled = int(gauge_length * risk_percent / 100)
        gauge = "|" * gauge_filled + "." * (gauge_length - gauge_filled)
        print(f"  Уровень угрозы:    [{gauge}] {risk_percent:.0f}%")
        print("\n" + "#" * 20)
# ЗАПУСК
def main():
    print("\n" + "=" * 80)
    print("ЗАПУСК КОНТЕЙНЕРОВ БЕЗОПАСНОСТИ (ЛР3 - Индивидуальное задание)")
    print("=" * 80)
    monitor = MemoryIsolationMonitor(
        vm_name="VM-Secure-01",
        allocated_memory_range=(0x10000, 0x2FFFF)
    )
    print("\nЭмуляция обращений к памяти...")
    test_addresses = [
        (0x15000, "read", "system_process"),
        (0x1A000, "write", "database"),
        (0x20000, "read", "application"),
        (0x28000, "execute", "kernel_module"),
        (0x12000, "write", "cache_service"),
        (0x2A000, "read", "network_stack"),
    ]
    violation_addresses = [
        (0x05000, "read", "malware"),
        (0x35000, "write", "suspicious"),
        (0x30000, "execute", "unknown_code"),
        (0x08000, "privileged_instruction", "rootkit"),
        (0x3A000, "read", "unauth_process"),
        (0x1000, "write", "exploit"),
        (0x40000, "execute", "shellcode"),
        (0x25000, "privileged_instruction", "vm_escape_attempt"),
    ]
    for addr, access_type, proc in test_addresses:
        monitor.check_memory_access(addr, access_type, proc)
        time.sleep(0.01)
    for addr, access_type, proc in violation_addresses:
        monitor.check_memory_access(addr, access_type, proc)
        time.sleep(0.01)
    mixed = [(0x18000, "read", "legit_app"), (0x33000, "write", "suspicious_app"), 
             (0x1C000, "execute", "trusted_code"), (0x38000, "read", "unknown")]
    for addr, access_type, proc in mixed:
        monitor.check_memory_access(addr, access_type, proc)
        time.sleep(0.01)
    table_presenter = TablePresenter(monitor)
    table_presenter.display_access_table(last_n_records=15)
    table_presenter.display_statistics_table()
    viz_presenter = VisualizationPresenter(monitor)
    viz_presenter.draw_risk_chart()
    viz_presenter.draw_access_timeline()
    viz_presenter.display_security_dashboard()
    print("\nПРОВЕРКА ЦЕЛОСТНОСТИ КОДА ГИПЕРВИЗОРА:")
    test_hash = hashlib.sha256(b"hypervisor_code_section").hexdigest()
    expected_hash = test_hash
    integrity_ok = monitor.verify_integrity(test_hash, expected_hash)
    print(f"  Результат: {'Целостность подтверждена' if integrity_ok else 'Нарушение целостности'}")
    print("\nДИНАМИЧЕСКОЕ ИЗМЕНЕНИЕ ПОЛИТИКИ БЕЗОПАСНОСТИ:")
    print("  Отключение фильтрации привилегированных инструкций...")
    monitor.apply_new_policy("privileged_instruction_filter", False)
    new_stats = monitor.get_statistics()
    print(f"  Новый статус 'privileged_instruction_filter': {new_stats['policies_active']['privileged_instruction_filter']}")
    print("\n  Повторная проверка привилегированной инструкции:")
    result = monitor.check_memory_access(0x08000, "privileged_instruction", "test_after_policy_change")
    print(f"  Результат: {'Разрешён' if result['is_legitimate'] else 'Заблокирован'}")
    monitor.apply_new_policy("privileged_instruction_filter", True)
    final_stats = monitor.get_statistics()
    print("\n" + "=" * 80)
    print("ИТОГОВЫЙ ОТЧЁТ")
    print("=" * 80)
    print(f"""
    --------------------------------------------------------------------------------
    |  Виртуальная машина:        {final_stats['vm_name']:<40} |
    |  Выделенный диапазон:        {final_stats['allocated_memory_range']:<40} |
    |  Всего обращений:            {final_stats['total_access_attempts']:<40} |
    |  Легитимных обращений:       {final_stats['legitimate_accesses']:<40} |
    |  Нарушений:                  {final_stats['violations_count']:<40} |
    |  Уровень нарушений:          {final_stats['violation_rate']:.2f}% {' ' * 37}|
    |  Статус защиты:              {'АКТИВЕН' if final_stats['violation_rate'] < 20 else 'ТРЕБУЕТ ВНИМАНИЯ':<40} |
    --------------------------------------------------------------------------------
    """)
if __name__ == "__main__":
    main()