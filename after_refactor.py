from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import List


@dataclass
class RegistrationData:
    """
    Model data registrasi mahasiswa.
    """
    name: str
    sks_taken: int
    prerequisite_completed: bool


# ===================== ABSTRAKSI (DIP) =====================

class IValidationRule(ABC):
    """
    Kontrak untuk semua rule validasi.
    Setiap rule harus mengimplementasikan method validate().
    """

    @abstractmethod
    def validate(self, data: RegistrationData) -> bool:
        """
        Melakukan validasi terhadap data registrasi.
        Mengembalikan True jika valid, False jika gagal.
        """
        pass


# ===================== RULE TERPISAH (SRP) =====================

class SksLimitRule(IValidationRule):
    """
    Rule untuk membatasi jumlah SKS maksimum.
    """

    def __init__(self, max_sks: int = 24):
        self.max_sks = max_sks

    def validate(self, data: RegistrationData) -> bool:
        if data.sks_taken > self.max_sks:
            print(f"❌ [SksLimitRule] SKS {data.sks_taken} melebihi batas maksimum {self.max_sks}.")
            return False
        print(f"✅ [SksLimitRule] SKS {data.sks_taken} masih dalam batas.")
        return True


class PrerequisiteRule(IValidationRule):
    """
    Rule untuk mengecek apakah prasyarat telah terpenuhi.
    """

    def validate(self, data: RegistrationData) -> bool:
        if not data.prerequisite_completed:
            print("❌ [PrerequisiteRule] Prasyarat belum terpenuhi.")
            return False
        print("✅ [PrerequisiteRule] Prasyarat telah terpenuhi.")
        return True


class MinSksRule(IValidationRule):
    """
    Rule tambahan: batas minimal SKS.
    (Contoh pembuktian OCP: rule baru tanpa ubah kode lama)
    """

    def __init__(self, min_sks: int = 12):
        self.min_sks = min_sks

    def validate(self, data: RegistrationData) -> bool:
        if data.sks_taken < self.min_sks:
            print(f"❌ [MinSksRule] SKS {data.sks_taken} kurang dari minimal {self.min_sks}.")
            return False
        print(f"✅ [MinSksRule] SKS {data.sks_taken} memenuhi minimal {self.min_sks}.")
        return True


# ===================== SERVICE KOORDINATOR (High-level) =====================

class RegistrationService:
    """
    Kelas high-level yang mengoordinasi proses validasi.
    Bergantung pada abstraksi IValidationRule (DIP).
    """

    def __init__(self, rules: List[IValidationRule]):
        # Dependency Injection: rules disuntikkan dari luar
        self.rules = rules

    def run_validation(self, data: RegistrationData) -> bool:
        print(f"\n=== Menjalankan validasi untuk {data.name} ===")

        for rule in self.rules:
            if not rule.validate(data):
                print(f"⛔ Registrasi {data.name} DITOLAK.")
                return False

        print(f"✅ Registrasi {data.name} DISETUJUI.")
        return True


if __name__ == "__main__":
    print("=== SESUDAH REFACTOR (SOLID + Dependency Injection) ===")

    # Definisikan semua rule yang ingin dipakai
    rules: List[IValidationRule] = [
        MinSksRule(min_sks=12),
        SksLimitRule(max_sks=24),
        PrerequisiteRule(),
    ]

    service = RegistrationService(rules)

    # 1. Data valid
    andi = RegistrationData(name="Andi", sks_taken=20, prerequisite_completed=True)
    service.run_validation(andi)

    # 2. SKS kebanyakan
    budi = RegistrationData(name="Budi", sks_taken=28, prerequisite_completed=True)
    service.run_validation(budi)

    # 3. Prasyarat belum terpenuhi
    cici = RegistrationData(name="Cici", sks_taken=18, prerequisite_completed=False)
    service.run_validation(cici)

    # 4. SKS terlalu sedikit (untuk menunjukkan MinSksRule)
    dodi = RegistrationData(name="Dodi", sks_taken=9, prerequisite_completed=True)
    service.run_validation(dodi)
