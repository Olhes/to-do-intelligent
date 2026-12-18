export interface Task {
  id: number;
  content: string;
  category: string;
  urgency: string;
  importance: string;
  created_at: string;
}

export interface Quadrant {
  id: string;
  title: string;
  color: string;
  tasks: Task[];
}

export interface EisenhowerMatrixModel {
  quadrants: Quadrant[];
}

export interface TaskEditState {
  taskId: number | null;
  content: string;
  isEditing: boolean;
}

export interface TaskMoveState {
  taskId: number | null;
  currentQuadrant: string;
  isMoving: boolean;
}
