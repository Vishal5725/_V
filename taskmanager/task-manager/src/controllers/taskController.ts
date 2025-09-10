export class TaskController {
    private tasks: Array<{ id: number; title: string; description: string; completed: boolean }> = [];
    private currentId: number = 1;

    public createTask(title: string, description: string): { id: number; title: string; description: string; completed: boolean } {
        const newTask = { id: this.currentId++, title, description, completed: false };
        this.tasks.push(newTask);
        return newTask;
    }

    public getTasks(): Array<{ id: number; title: string; description: string; completed: boolean }> {
        return this.tasks;
    }

    public getTaskById(id: number): { id: number; title: string; description: string; completed: boolean } | undefined {
        return this.tasks.find(task => task.id === id);
    }

    public updateTask(id: number, title?: string, description?: string, completed?: boolean): { id: number; title: string; description: string; completed: boolean } | undefined {
        const task = this.getTaskById(id);
        if (task) {
            if (title !== undefined) task.title = title;
            if (description !== undefined) task.description = description;
            if (completed !== undefined) task.completed = completed;
            return task;
        }
        return undefined;
    }

    public deleteTask(id: number): boolean {
        const index = this.tasks.findIndex(task => task.id === id);
        if (index !== -1) {
            this.tasks.splice(index, 1);
            return true;
        }
        return false;
    }
}