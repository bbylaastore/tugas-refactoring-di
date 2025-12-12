from dataclasses import dataclass


@dataclass
class RegistrationData:
    """
    Model sederhana untuk data registrasi mahasiswa.
    """
    name: str
    sks_taken: int
    prerequisite_completed: bool


class ValidatorManager:
    """
    God Class: Menangani semua jenis validasi sekaligus.
    Melanggar SRP, OCP, dan DIP.
    """

    def validate(self, data: RegistrationData) -> bool:
        print(f"Memulai validasi untuk mahasiswa: {data.name}")

        # Validasi SKS (hardcoded) -> pelanggaran SRP & OCP
        if data.sks_taken > 24:
            print("❌ SKS melebihi batas maksimum (24 SKS).")
            return False

        # Validasi prasyarat (hardcoded) -> pelanggaran SRP & OCP
        if not data.prerequisite_completed:
            print("❌ Prasyarat mata kuliah belum terpenuhi.")
            return False

        # Jika ke depan ada rule baru, akan ditambah if/elif di sini lagi
        # -> membuat method membesar dan sulit dirawat (code smell)

        print("✅ Semua validasi berhasil. Registrasi disetujui.")
        return True


if __name__ == "__main__":
    print("=== SEBELUM REFACTOR (God Class) ===")

    # 1. Data valid
    andi = RegistrationData(name="Andi", sks_taken=20, prerequisite_completed=True)
    vm = ValidatorManager()
    print("\n>>> Test kasus 1: Data valid")
    vm.validate(andi)

    # 2. SKS kebanyakan
    budi = RegistrationData(name="Budi", sks_taken=28, prerequisite_completed=True)
    print("\n>>> Test kasus 2: SKS melebihi batas")
    vm.validate(budi)

    # 3. Prasyarat belum terpenuhi
    cici = RegistrationData(name="Cici", sks_taken=18, prerequisite_completed=False)
    print("\n>>> Test kasus 3: Prasyarat belum terpenuhi")
    vm.validate(cici)
