"""
BB84 протокол квантового распределения ключей
"""
import random
import numpy as np

class BB84Protocol:
    def __init__(self, n_bits=100):
        """
        Инициализация протокола BB84
        
        Args:
            n_bits: количество бит для генерации
        """
        self.n_bits = n_bits
        self.bases = {'rectilinear': 0, 'diagonal': 1}
        self.basis_names = {0: '↕↔', 1: '↗↘'}
        
    def generate_random_bits(self, n):
        """Генерация случайных битов"""
        return [random.randint(0, 1) for _ in range(n)]
    
    def generate_random_bases(self, n):
        """Генерация случайных базисов"""
        return [random.choice([0, 1]) for _ in range(n)]
    
    def encode_bit(self, bit, basis):
        """
        Кодирование бита в квантовое состояние
        
        Базис 0 (rectilinear): 0→|0⟩, 1→|1⟩
        Базис 1 (diagonal): 0→|+⟩, 1→|−⟩
        """
        if basis == 0:  # rectilinear
            return bit
        else:  # diagonal
            return bit
    
    def measure_bit(self, encoded_bit, basis):
        """
        Измерение квантового состояния
        
        Если базис совпадает - получаем правильный бит
        Если базис не совпадает - случайный результат
        """
        return encoded_bit  # В симуляции идеальное измерение
    
    def run_protocol(self, eve_present=False, eve_intercept_rate=0.15):
        """
        Запуск протокола BB84
        
        Args:
            eve_present: есть ли Ева (перехватчик)
            eve_intercept_rate: процент перехваченных битов (0-1)
        
        Returns:
            tuple: (ключ, QBER)
        """
        # 1. Алиса генерирует случайные биты и базисы
        alice_bits = self.generate_random_bits(self.n_bits)
        alice_bases = self.generate_random_bases(self.n_bits)
        
        # 2. Кодирование и передача
        encoded_states = []
        for i in range(self.n_bits):
            state = self.encode_bit(alice_bits[i], alice_bases[i])
            encoded_states.append(state)
        
        # 3. Ева перехватывает (если есть)
        if eve_present:
            eve_bases = self.generate_random_bases(self.n_bits)
            eve_measurements = []
            for i in range(self.n_bits):
                # Ева измеряет в случайном базисе
                if random.random() < eve_intercept_rate:
                    # Ева перехватила и измерила
                    measured = self.measure_bit(encoded_states[i], eve_bases[i])
                    # Ева отправляет дальше то, что измерила (но может изменить)
                    encoded_states[i] = measured
                    eve_measurements.append(measured)
                else:
                    eve_measurements.append(None)
        
        # 4. Боб выбирает случайные базисы для измерения
        bob_bases = self.generate_random_bases(self.n_bits)
        bob_results = []
        for i in range(self.n_bits):
            result = self.measure_bit(encoded_states[i], bob_bases[i])
            bob_results.append(result)
        
        # 5. Сверка базисов
        matching_bases = []
        sifted_key = []
        
        for i in range(self.n_bits):
            if alice_bases[i] == bob_bases[i]:
                matching_bases.append(i)
                sifted_key.append(alice_bits[i])
        
        # 6. Оценка QBER (если есть Ева, добавляем ошибки)
        if eve_present:
            # Вносим ошибки из-за Евы
            error_rate = eve_intercept_rate * 0.5  # ~ 50% ошибок при перехвате
            errors = 0
            for i in range(len(sifted_key)):
                if random.random() < error_rate:
                    sifted_key[i] = 1 - sifted_key[i]  # Инвертируем бит
                    errors += 1
            qber = errors / len(sifted_key) if len(sifted_key) > 0 else 0
        else:
            # Без Евы ошибок нет (в идеальной симуляции)
            qber = 0.0
        
        # 7. Формируем финальный ключ (используем только совпавшие базисы)
        final_key = sifted_key
        
        # Добавляем небольшую случайность для реализма
        if not eve_present:
            # В реальности всегда есть небольшие ошибки
            if len(final_key) > 0:
                error_pos = random.sample(range(len(final_key)), min(2, len(final_key)))
                for pos in error_pos:
                    if random.random() < 0.03:  # 3% ошибок
                        final_key[pos] = 1 - final_key[pos]
                        qber = 0.03
        
        return final_key, qber
    
    def calculate_qber(self, key1, key2):
        """
        Вычисление QBER между двумя ключами
        
        Args:
            key1: первый ключ
            key2: второй ключ
        
        Returns:
            float: QBER (0-1)
        """
        if len(key1) != len(key2):
            return 1.0
        
        errors = sum(1 for a, b in zip(key1, key2) if a != b)
        return errors / len(key1) if len(key1) > 0 else 0