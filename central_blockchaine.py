import hashlib
import time

# ------------------------------------------
# تعريف البلوك
# ------------------------------------------
class StudentBlock:
    def __init__(self, num, prev_hash, content):
        self.num = num                       # رقم البلوك
        self.prev_hash = prev_hash           # هاش البلوك السابق
        self.content = content               # محتوى البلوك
        self.created_at = int(time.time())   # وقت الانشاء
        self.hash = self.calculate_hash()    # هاش البلوك الحالي

    def calculate_hash(self):
        # خلط جميع المعلومات لعمل هاش
        to_hash = f"{self.num}|{self.created_at}|{self.content}|{self.prev_hash}"
        return hashlib.sha256(to_hash.encode()).hexdigest()

# ------------------------------------------
# تعريف البلوك تشين المركزي
# ------------------------------------------
class StudentBlockchain:
    def __init__(self, author):
        self.blocks = []        # كل البلوكات هنا
        self.author = author    # اسم الكاتب
        self.create_first_block()

    def create_first_block(self):
        # البلوك الأول
        first_block = StudentBlock(0, "0", "Genesis Block")
        self.blocks.append(first_block)

    def last_block(self):
        return self.blocks[-1]

    def add_block(self, content):
        prev = self.last_block()
        new_block = StudentBlock(prev.num + 1, prev.hash, content)
        self.blocks.append(new_block)
        return new_block

    def show_block(self, num):
        for blk in self.blocks:
            if blk.num == num:
                return {
                    "Number": blk.num,
                    "Content": blk.content,
                    "Hash": blk.hash,
                    "Previous": blk.prev_hash,
                    "CreatedBy": self.author,
                    "Time": blk.created_at
                }
        return None

    def show_all_blocks(self):
        all_blocks = []
        for blk in self.blocks:
            all_blocks.append({
                "Number": blk.num,
                "Content": blk.content,
                "Hash": blk.hash,
                "Previous": blk.prev_hash,
                "CreatedBy": self.author,
                "Time": blk.created_at
            })
        return all_blocks

    def edit_block(self, num, new_content):
        """تغيير محتوى البلوك وإعادة حساب الهاش"""
        for blk in self.blocks:
            if blk.num == num:
                blk.content = new_content
                blk.hash = blk.calculate_hash()
                return blk
        return None

# ------------------------------------------
# مثال على الاستخدام
# ------------------------------------------
if __name__ == "__main__":
    chain = StudentBlockchain(author="رواء أبوموسى")

    # إضافة بلوكات جديدة
    chain.add_block("Transaction from student 1")
    chain.add_block("Transaction from student 2")

    # عرض كل البلوكات
    print("📜 كل البلوكات:")
    for b in chain.show_all_blocks():
        print(b)

    # عرض بلوك معين
    print("\n📥 جلب البلوك رقم 1:")
    print(chain.show_block(1))

    # تعديل بلوك
    print("\n⚒ تعديل البلوك رقم 1:")
    chain.edit_block(1, "Updated transaction by student")
    print(chain.show_block(1))