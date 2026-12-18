import { Task, Quadrant, EisenhowerMatrixModel, TaskEditState, TaskMoveState } from '../model/types';

class EisenhowerViewModel {
  private model: EisenhowerMatrixModel;
  private editState: TaskEditState;
  private moveState: TaskMoveState;

  constructor() {
    this.model = {
      quadrants: [
        { id: 'q1', title: '🔴 Urgente e Importante', color: '#DC143C', tasks: [] },
        { id: 'q2', title: '🔵 Importante, No Urgente', color: '#0047AB', tasks: [] },
        { id: 'q3', title: '🟢 Urgente, No Importante', color: '#50C878', tasks: [] },
        { id: 'q4', title: '🟡 Ni Urgente ni Importante', color: '#FFEF00', tasks: [] },
      ]
    };
    this.editState = { taskId: null, content: '', isEditing: false };
    this.moveState = { taskId: null, currentQuadrant: '', isMoving: false };
  }

  async loadData(): Promise<void> {
    try {
      const response = await fetch('/api/tasks');
      const tasks: Task[] = await response.json();
      this.distributeTasksToQuadrants(tasks);
    } catch (error) {
      console.error('Error loading tasks:', error);
    }
  }

  private distributeTasksToQuadrants(tasks: Task[]): void {
    this.model.quadrants.forEach(q => q.tasks = []);
    
    tasks.forEach(task => {
      const quadrant = this.getQuadrantForTask(task);
      if (quadrant) {
        quadrant.tasks.push(task);
      }
    });
  }

  private getQuadrantForTask(task: Task): Quadrant | null {
    const isUrgent = task.urgency === 'Urgente';
    const isImportant = task.importance === 'Importante';

    if (isUrgent && isImportant) return this.model.quadrants[0];
    if (!isUrgent && isImportant) return this.model.quadrants[1];
    if (isUrgent && !isImportant) return this.model.quadrants[2];
    return this.model.quadrants[3];
  }

  getModel(): EisenhowerMatrixModel {
    return this.model;
  }

  // Edit State Management
  startEdit(taskId: number, content: string): void {
    this.editState = { taskId, content, isEditing: true };
  }

  saveEdit(newContent: string): void {
    if (this.editState.taskId) {
      // API call to update task
      this.editState = { taskId: null, content: '', isEditing: false };
    }
  }

  cancelEdit(): void {
    this.editState = { taskId: null, content: '', isEditing: false };
  }

  getEditState(): TaskEditState {
    return this.editState;
  }

  // Move State Management
  startMove(taskId: number, currentQuadrant: string): void {
    this.moveState = { taskId, currentQuadrant, isMoving: true };
  }

  executeMove(newUrgency: string, newImportance: string): void {
    if (this.moveState.taskId) {
      // API call to update task quadrant
      this.moveState = { taskId: null, currentQuadrant: '', isMoving: false };
    }
  }

  cancelMove(): void {
    this.moveState = { taskId: null, currentQuadrant: '', isMoving: false };
  }

  getMoveState(): TaskMoveState {
    return this.moveState;
  }
}

export default EisenhowerViewModel;
