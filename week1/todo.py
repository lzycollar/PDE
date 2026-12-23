# todo.py 待办清单
tasks = []
next_id = 0
while True:
    print("\n====待办清单=====")
    print("1.添加 2.查看 3.修改 4.删除 0.退出")
    choice = input("请选择:")
    # 添加
    if choice == "1":
        title = input("新任务内容:")
        tasks.append({"id": next_id, "title": title})
        print(f"已添加:{title}")
        next_id += 1
    # 查看
    elif choice == "2":
        if len(tasks) == 0:
            print("清单是空的，先添加几条")
        else:
            for t in tasks:
                print(f"{t["id"]}.{t["title"]}")
    # 修改
    elif choice == "3":
        num = input("要修改第几条?请输入编号:")
        for t in tasks:
            if str(t["id"]) == num:
                t["title"] = input("改成什么:")
                print("已修改")
                break
        else:
            print("没找到这个编号")
    # 删除
    elif choice == "4":
        num = input("要删第几条?请输入编号:")
        for t in tasks:
            if str(t["id"]) == num:
                tasks.remove(t)
                print("已删除")
                break
            else:
                print("没有找到编号，无法删除")
    # 退出
    elif choice == "0":
        print("再见")
        break
    else:
        print("编号不正确，请再输入")







