

from student import Student

class StudentMS:
    def __init__(self):
        self.student_dict = {}
        self.fr = open('stu.txt', 'r', encoding='utf-8')
        all_lines = self.fr.readlines()
        self.fr.close()
        for line in all_lines:
            line = line.strip()
            if not line:
                continue
            stu = Student.generate(line)
            self.student_dict[stu.name] = stu
        print(f'学生管理系统加载完成,读取了{len(all_lines)}条记录')
        self.fw = None

    def add(self):
        name = input('请输入名字：')
        if name in self.student_dict:
            is_continue = input('名字已存在，输入"y"继续，输入其他则结束：')
            if is_continue != 'y':
                return None
        gender = input('请输入性别：')
        tel = input('请输入电话：')
        age = input('请输入年龄：')
        info = input('请输入信息：')
        stu = Student(name, gender, tel, age, info)
        self.student_dict[stu.name] = stu
        print(f'添加成功,')
        return True

    def delete(self):
        name = input('请输入要删除的名字：')
        if name in self.student_dict:
            del self.student_dict[name]
            print('删除成功')
        else:
            print('学生名字不存在，请重试')

    def query(self):
        name = input('请输入要查找的名字：')
        if name in self.student_dict:
            stu = self.student_dict[name]
            print(f"姓名: {stu.name}, 性别: {stu.gender}, 电话: {stu.tel}, 年龄: {stu.age}, 信息: {stu.info}")
        else:
            print('查无此人，请检查名字是否输入正确。')

    def show(self):
        for name in self.student_dict:
           stu = self.student_dict[name]
           print(f"姓名: {stu.name}, 性别: {stu.gender}, 电话: {stu.tel}, 年龄: {stu.age}, 信息: {stu.info}")

    def save(self):
        self.fw = open('stu.txt', 'w',encoding='utf-8')
        for name,stu in self.student_dict.items():
            self.fw.write(str(stu)+'\n')
        self.fw.close()

    @staticmethod
    def print_info():
        print("=====黑马程序员学生管理系统V2.0=====")
        print("=====请输入你的选择序号=====")
        print("=====1. 新增学生")
        print("=====2. 修改学生")
        print("=====3. 删除学生")
        print("=====4. 查询学生")
        print("=====5. 显示全部")
        print("=====6. 保存信息")
        print("=====0. 退出系统")
        print("==========")

        return input("请输入你的选择序号：")

