class Task {
    id: number;
    title: string;
    description: string;
    completed: boolean;

    constructor(id: number, title: string, description: string, completed: boolean = false) {
        this.id = id;
        this.title = title;
        this.description = description;
        this.completed = completed;
    }

    toggleCompletion() {
        this.completed = !this.completed;
    }

    updateDetails(title: string, description: string) {
        this.title = title;
        this.description = description;
    }
}

export default Task;