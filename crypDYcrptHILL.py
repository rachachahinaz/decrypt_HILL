import numpy as np


class HillCipher:
    def __init__(self, A, B, C, D):
        # إنشاء مصفوفة المفتاح 2x2
        self.key_matrix = np.array([[A, B], [C, D]])  # المصفوفة المستخدمة في التشفير
        self.inv_key_matrix = self.inverse_matrix(self.key_matrix)

    # دالة لحساب المحدد لمصفوفة 2x2 modulo 26
    def determinant(self, matrix):
        return (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % 26

    # دالة لحساب العكس المودولي لعدد ما modulo 26
    def mod_inverse(self, a, m):
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        return None

    # دالة لحساب عكس المصفوفة 2x2 modulo 26
    def inverse_matrix(self, matrix):
        det = self.determinant(matrix)
        det_inv = self.mod_inverse(det, 26)
        if det_inv is None:
            return None  # العكس غير ممكن

        # حساب المصفوفة العكسية
        inv_matrix = np.array([[matrix[1][1] * det_inv % 26, -matrix[0][1] * det_inv % 26],
                               [-matrix[1][0] * det_inv % 26, matrix[0][0] * det_inv % 26]])

        # التأكد من أن جميع القيم إيجابية modulo 26
        inv_matrix = inv_matrix % 26
        return inv_matrix

    # دالة لضرب مصفوفتين 2x2
    def multiply_matrices(self, mat1, mat2):
        result = np.dot(mat1, mat2) % 26
        return result

    # دالة لتشفير النص باستخدام تشفير هيل
    def encrypt(self, message):
        message = message.replace(" ", "").upper()  # إزالة الفراغات وتحويل النص إلى حروف كبيرة

        # إذا كان طول النص فرديًا، نضيف فراغ في النهاية
        if len(message) % 2 != 0:
            message += " "

        encrypted = ""

        # تقسيم النص إلى كتل مكونة من حرفين
        for i in range(0, len(message), 2):
            block = [ord(message[i]) - ord('A'), ord(message[i + 1]) - ord('A')]

            # تحويل الكتلة إلى مصفوفة وضربها في المصفوفة المفتاحية
            encrypted_block = self.multiply_matrices(self.key_matrix, np.array(block).reshape(2, 1))

            # إضافة الحروف المشفرة إلى النتيجة
            encrypted += chr(encrypted_block[0][0] + ord('A'))
            encrypted += chr(encrypted_block[1][0] + ord('A'))

        return encrypted

    # دالة لفك تشفير النص باستخدام تشفير هيل
    def decrypt(self, message, original_message):
        message = message.replace(" ", "").upper()
        decrypted = ""

        # تقسيم النص المشفر إلى كتل مكونة من حرفين
        for i in range(0, len(message), 2):
            block = [ord(message[i]) - ord('A'), ord(message[i + 1]) - ord('A')]

            # تحويل الكتلة إلى مصفوفة وضربها في المصفوفة العكسية
            decrypted_block = self.multiply_matrices(self.inv_key_matrix, np.array(block).reshape(2, 1))

            # إضافة الحروف المفكوكة إلى النتيجة
            decrypted += chr(int(decrypted_block[0][0]) + ord('A'))
            decrypted += chr(int(decrypted_block[1][0]) + ord('A'))

        # إعادة الفراغات إلى الأماكن الصحيحة بناءً على الرسالة الأصلية
        decrypted_message = self.add_spaces(decrypted, original_message)
        return decrypted_message

    # دالة لإعادة الفراغات إلى أماكنها الأصلية في النص المفكوك
    def add_spaces(self, decrypted, original_message):
        decrypted_list = list(decrypted)
        original_message = original_message.replace(" ", "")

        # إضافة الفراغات إلى النص المفكوك بناءً على الرسالة الأصلية
        decrypted_with_spaces = ""
        decrypted_index = 0
        for i in range(len(original_message)):
            decrypted_with_spaces += decrypted_list[decrypted_index]
            decrypted_index += 1
            if original_message[i] == " ":
                decrypted_with_spaces += " "

        return decrypted_with_spaces.strip()  # إزالة الفراغ في نهاية النص


# دالة رئيسية لتنفيذ التشفير وفك التشفير
def main():
    print("أدخل عناصر المصفوفة 2x2 (A، B، C، D):")
    A = int(input("A: "))
    B = int(input("B: "))
    C = int(input("C: "))
    D = int(input("D: "))

    # التشفير
    cipher = HillCipher(A, B, C, D)
    message = input("أدخل الرسالة لتشفيرها (يمكنك تضمين الفراغات): ")
    encrypted_message = cipher.encrypt(message)
    print(f"الرسالة المشفرة: {encrypted_message}")

    # فك التشفير
    decrypted_message = cipher.decrypt(encrypted_message, message)
    print(f"الرسالة المفكوكة: {decrypted_message}")


# تشغيل البرنامج
if __name__ == "__main__":
    main()
