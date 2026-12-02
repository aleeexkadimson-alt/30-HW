def remove_task(tasks,completed):
    while completed in tasks: #for ne polucilos, c while srazu rabotaet
        tasks.remove(completed) 
tasks = ["read", "read", "walk", "read"] 
remove_task(tasks,"read")
print("After completion:", tasks)

remove_task(tasks,"cook")
print("After missing task:", tasks)