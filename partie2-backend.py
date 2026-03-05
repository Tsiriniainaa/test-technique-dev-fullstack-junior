class Task:
 def __init__(self, name, project, priority,
is_blocked=False, block_reason=None):
    self.name = name
    self.project = project
    self.priority = priority # 1 = haute, 3 = basse
    self.is_blocked = is_blocked
    self.block_reason = block_reason

tasks = [Task(...), Task(...), ...]

# FONCTION DE FILTRAGE ET TRI :

# Prototype de la fonction 
# def get_blocked_tasks_sorted(tasks: list[Task]) -> list[Task]:
    #  tasks : liste de Task
    # retourne : liste de Task filtrées et triées

# Implementation
def get_blocked_tasks_sorted(tasks: list[Task]) -> list[Task]:
    
    # filtrer les tâches bloquées
    blocked_tasks = [task for task in tasks if task.is_blocked]

    # trier par priorité puis par nom
    sorted_tasks = sorted(blocked_tasks, key=lambda t: (t.priority, t.name))

    return sorted_tasks

# METHODE DE MISE A JOUR AVEC VLIDATION :   
def mark_task_blocked(task: Task, block_reason: str):
    # Validation : la raison ne doit pas être vide ou juste des espaces
    if not block_reason or block_reason.strip() == "":
        raise ValueError("block_reason doit être renseignée et non vide")

    task.is_blocked = True
    task.block_reason = block_reason

    # Description :
    # """
    # Marque une tâche comme bloquée avec une raison valide.
    
    # Args:
    #     task (Task): La tâche à mettre à jour.
    #     block_reason (str): La raison du blocage.
    
    # Raises:
    # Validation :
    #     - Si la tâche est bloquée (is_blocked = True), 
    #     alors block_reason ne doit pas être vide ni composé uniquement d'espaces.
    #     ValueError: Si block_reason est vide ou contient seulement des espaces.
                # Code correspondant :
                    #  if not block_reason or block_reason.strip() == "":
                        # raise ValueError("block_reason doit être renseignée et non vide")
    # """