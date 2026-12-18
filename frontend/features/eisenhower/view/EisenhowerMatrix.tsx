"use client";

import React, { useState, useEffect } from "react";
import { TaskNote } from "./TaskNote";
import { ControlWheel } from "./ControlWheel";
import { GeometricBackground } from "./GeometricBackground";
import { X, Edit2, Trash2, GripVertical, Move } from "lucide-react";

type QuadrantType = "urgent-important" | "important-noturgent" | "urgent-notimportant" | "noturgent-notimportant" | null;

interface Task {
  id: number;
  content: string;
  category: string;
  priority: string;
  urgency: string;
  importance: string;
  is_reminder: boolean;
}

export const EisenhowerMatrix = () => {
  const [expandedQuadrant, setExpandedQuadrant] = useState<QuadrantType>(null);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [editingTask, setEditingTask] = useState<number | null>(null);
  const [editContent, setEditContent] = useState("");

  const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

  // Cargar tareas del backend
  const loadTasks = () => {
    fetch(`${apiUrl}/api/tasks/all`)
      .then((res) => res.json())
      .then((data) => {
        if (data.tasks) {
          setTasks(data.tasks);
        }
      })
      .catch((err) => console.error("Error loading tasks:", err));
  };

  useEffect(() => {
    loadTasks();
  }, [apiUrl]);

  const handleQuadrantClick = (quadrant: QuadrantType) => {
    setExpandedQuadrant(quadrant);
  };

  const handleCloseExpanded = () => {
    setExpandedQuadrant(null);
  };

  const handleDeleteTask = (taskId: number) => {
    fetch(`${apiUrl}/api/tasks/${taskId}`, {
      method: "DELETE",
    })
      .then((res) => res.json())
      .then(() => {
        setTasks(tasks.filter((t) => t.id !== taskId));
      })
      .catch((err) => console.error("Error deleting task:", err));
  };

  const handleEditTask = (taskId: number, content: string) => {
    setEditingTask(taskId);
    setEditContent(content);
  };

  const handleSaveEdit = (taskId: number) => {
    // Aquí se implementaría la actualización en el backend
    // Por ahora solo actualizamos el estado local
    setTasks(tasks.map((t) => (t.id === taskId ? { ...t, content: editContent } : t)));
    setEditingTask(null);
    setEditContent("");
  };

  const handleCancelEdit = () => {
    setEditingTask(null);
    setEditContent("");
  };

  const moveTaskToQuadrant = (taskId: number, quadrant: Exclude<QuadrantType, null>) => {
    // Determinar urgencia e importancia según el cuadrante
    let urgency = "Normal";
    let importance = "No Importante";

    switch (quadrant) {
      case "urgent-important":
        urgency = "Urgente";
        importance = "Importante";
        break;
      case "important-noturgent":
        urgency = "Normal";
        importance = "Importante";
        break;
      case "urgent-notimportant":
        urgency = "Urgente";
        importance = "No Importante";
        break;
      case "noturgent-notimportant":
        urgency = "Normal";
        importance = "No Importante";
        break;
    }

    // Actualizar la tarea en el backend
    fetch(`${apiUrl}/api/tasks/${taskId}?urgency=${urgency}&importance=${importance}`, {
      method: "PUT",
    })
      .then((res) => res.json())
      .then(() => {
        // Recargar tareas
        return fetch(`${apiUrl}/api/tasks/all`);
      })
      .then((res) => res.json())
      .then((data) => {
        if (data.tasks) {
          setTasks(data.tasks);
        }
      })
      .catch((err) => console.error("Error moving task:", err));
  };

  const handleDrop = (e: React.DragEvent, quadrant: QuadrantType) => {
    e.preventDefault();
    const taskId = parseInt(e.dataTransfer.getData("taskId"));

    if (!taskId || !quadrant) return;

    moveTaskToQuadrant(taskId, quadrant);
  };

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
  };

  const getTasksForQuadrant = (quadrant: QuadrantType): Task[] => {
    if (!quadrant) return [];
    
    return tasks.filter((task) => {
      const isUrgent = task.urgency === "Urgente";
      const isImportant = task.importance === "Importante";
      
      switch (quadrant) {
        case "urgent-important":
          return isUrgent && isImportant;
        case "important-noturgent":
          return !isUrgent && isImportant;
        case "urgent-notimportant":
          return isUrgent && !isImportant;
        case "noturgent-notimportant":
          return !isUrgent && !isImportant;
        default:
          return false;
      }
    });
  };

  const quadrantData = {
    "urgent-important": {
      title: "Urgente e Importante",
      gradient: "from-rose-600/80 to-pink-700/80",
      variant: "urgent" as const,
      tasks: getTasksForQuadrant("urgent-important"),
    },
    "important-noturgent": {
      title: "Importante, No Urgente",
      gradient: "from-blue-600/80 to-indigo-700/80",
      variant: "important" as const,
      tasks: getTasksForQuadrant("important-noturgent"),
    },
    "urgent-notimportant": {
      title: "Urgente, No Importante",
      gradient: "from-teal-500/80 to-emerald-700/80",
      variant: "delegate" as const,
      tasks: getTasksForQuadrant("urgent-notimportant"),
    },
    "noturgent-notimportant": {
      title: "Ni Urgente ni Importante",
      gradient: "from-amber-500/80 to-orange-600/80",
      variant: "eliminate" as const,
      tasks: getTasksForQuadrant("noturgent-notimportant"),
    },
  };

  const quadrantShortLabels: Record<Exclude<QuadrantType, null>, string> = {
    "urgent-important": "Hacer ya",
    "important-noturgent": "Planear",
    "urgent-notimportant": "Delegar",
    "noturgent-notimportant": "Descartar",
  };

  // Componente Post-it Glassmorphism
  const PostIt = ({ task, quadrant, onMoveTask }: { task: Task; quadrant: QuadrantType; onMoveTask: (taskId: number, q: Exclude<QuadrantType, null>) => void }) => {
    const isEditing = editingTask === task.id;
    const [isDragging, setIsDragging] = useState(false);
    const [showMoveOptions, setShowMoveOptions] = useState(false);

    const moveDestinations = (Object.keys(quadrantData) as Exclude<QuadrantType, null>[]).filter((q) => q !== quadrant);
    
    const handleDragStart = (e: React.DragEvent) => {
      e.dataTransfer.setData("taskId", task.id.toString());
      setIsDragging(true);
    };
    
    const handleDragEnd = () => {
      setIsDragging(false);
    };

    // Colores dinámicos según cuadrante
    const getQuadrantColors = (quad: QuadrantType) => {
      switch (quad) {
        case "urgent-important":
          return {
            bg: "bg-rose-500/15",
            border: "border-rose-400/50",
            shadow: "shadow-[0_0_15px_rgba(244,63,94,0.2)]",
            icon: "text-rose-400",
            hoverEdit: "hover:bg-rose-500/20",
            hoverDelete: "hover:bg-rose-500/30"
          };
        case "important-noturgent":
          return {
            bg: "bg-blue-500/15",
            border: "border-blue-400/50",
            shadow: "shadow-[0_0_15px_rgba(59,130,246,0.2)]",
            icon: "text-blue-400",
            hoverEdit: "hover:bg-blue-500/20",
            hoverDelete: "hover:bg-blue-500/30"
          };
        case "urgent-notimportant":
          return {
            bg: "bg-amber-500/15",
            border: "border-amber-400/50",
            shadow: "shadow-[0_0_15px_rgba(251,191,36,0.2)]",
            icon: "text-amber-400",
            hoverEdit: "hover:bg-amber-500/20",
            hoverDelete: "hover:bg-amber-500/30"
          };
        case "noturgent-notimportant":
          return {
            bg: "bg-emerald-500/15",
            border: "border-emerald-400/50",
            shadow: "shadow-[0_0_15px_rgba(16,185,129,0.2)]",
            icon: "text-emerald-400",
            hoverEdit: "hover:bg-emerald-500/20",
            hoverDelete: "hover:bg-emerald-500/30"
          };
        default:
          return {
            bg: "bg-gray-500/15",
            border: "border-gray-400/50",
            shadow: "shadow-[0_0_15px_rgba(107,114,128,0.2)]",
            icon: "text-gray-400",
            hoverEdit: "hover:bg-gray-500/20",
            hoverDelete: "hover:bg-gray-500/30"
          };
      }
    };

    const colors = getQuadrantColors(quadrant);
    
    return (
      <div 
        draggable
        onDragStart={handleDragStart}
        onDragEnd={handleDragEnd}
        className={`backdrop-blur-md ${colors.bg} ${colors.border} ${colors.shadow} border rounded-xl min-h-[200px] flex flex-col justify-between p-4 cursor-move relative group transition-all duration-300 ${isDragging ? 'opacity-50 scale-95' : 'hover:scale-[1.02]'}`}
      >
        {/* Contenido de la tarea */}
        <div className="flex-1">
          {isEditing ? (
            <div className="flex flex-col gap-2">
              <textarea
                value={editContent}
                onChange={(e) => setEditContent(e.target.value)}
                className="w-full p-2 text-sm bg-white/10 rounded border border-white/20 text-white placeholder-white/50"
                rows={3}
                autoFocus
              />
              <div className="flex gap-2">
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    handleSaveEdit(task.id);
                  }}
                  className="px-3 py-1.5 bg-green-500/80 text-white text-xs rounded-lg hover:bg-green-500 transition-colors"
                >
                  Guardar
                </button>
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    handleCancelEdit();
                  }}
                  className="px-3 py-1.5 bg-gray-500/80 text-white text-xs rounded-lg hover:bg-gray-500 transition-colors"
                >
                  Cancelar
                </button>
              </div>
            </div>
          ) : (
            <>
              <p className="text-white font-semibold text-base leading-snug">{task.content}</p>
              <div className="mt-2 flex flex-wrap gap-2">
                <span className="text-xs px-2 py-1 bg-white/10 rounded-full text-white/70">
                  {task.category}
                </span>
                <span className="text-xs px-2 py-1 bg-white/10 rounded-full text-white/70">
                  {task.priority}
                </span>
              </div>
            </>
          )}
        </div>

        {/* Barra inferior de acciones */}
        {!isEditing && (
          showMoveOptions ? (
            <div className="mt-4 pt-3 border-t border-white/15">
              <div className="flex items-center mb-2">
                <span className="text-white/50 text-xs uppercase tracking-wider">Mover a:</span>
                <button
                  onClick={(e) => {
                    e.stopPropagation();
                    setShowMoveOptions(false);
                  }}
                  className="ml-auto text-white/40 hover:text-white transition-colors"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              </div>
              <div className="grid grid-cols-3 gap-2">
                {moveDestinations.map((q, i) => (
                  <button
                    key={q}
                    onClick={(e) => {
                      e.stopPropagation();
                      onMoveTask(task.id, q);
                    }}
                    title={quadrantData[q].title}
                    style={{ animationDelay: `${i * 90}ms` }}
                    className={`move-option-in px-2 py-1.5 rounded-lg text-xs font-medium text-white bg-gradient-to-br ${quadrantData[q].gradient} border border-white/25 hover:scale-105 hover:shadow-[0_0_12px_rgba(255,255,255,0.3)] transition-all`}
                  >
                    {quadrantShortLabels[q]}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="mt-4 pt-3 border-t border-white/15 grid grid-cols-3 gap-2">
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  handleEditTask(task.id, task.content);
                }}
                className={`flex items-center justify-center gap-1.5 p-2 rounded-lg ${colors.hoverEdit} transition-colors`}
              >
                <Edit2 className={`w-4 h-4 ${colors.icon}`} />
                <span className="text-xs text-white/80">Modificar</span>
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  handleDeleteTask(task.id);
                }}
                className={`flex items-center justify-center gap-1.5 p-2 rounded-lg ${colors.hoverDelete} transition-colors`}
              >
                <Trash2 className={`w-4 h-4 ${colors.icon}`} />
                <span className="text-xs text-white/80">Eliminar</span>
              </button>
              <button
                onClick={(e) => {
                  e.stopPropagation();
                  setShowMoveOptions(true);
                }}
                className={`flex items-center justify-center gap-1.5 p-2 rounded-lg ${colors.hoverEdit} transition-colors`}
              >
                <Move className={`w-4 h-4 ${colors.icon}`} />
                <span className="text-xs text-white/80">Mover</span>
              </button>
            </div>
          )
        )}
      </div>
    );
  };

  if (expandedQuadrant) {
    const data = quadrantData[expandedQuadrant];
    return (
      <div className="fixed inset-0 z-50 bg-gradient-to-br from-slate-900/95 to-slate-800/95 backdrop-blur-xl flex flex-col quadrant-expand-enter">
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b border-white/20">
          <h2 className="text-2xl font-bold text-white">{data.title}</h2>
          <button
            onClick={handleCloseExpanded}
            className="p-2 rounded-full bg-white/10 hover:bg-white/20 transition-all"
          >
            <X className="w-6 h-6 text-white" />
          </button>
        </div>

        {/* Content with scroll */}
        <div className="flex-1 overflow-y-auto p-6 md:p-12">
          <div className="max-w-7xl mx-auto grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-5">
            {data.tasks.length > 0 ? (
              data.tasks.map((task) => <PostIt key={task.id} task={task} quadrant={expandedQuadrant} onMoveTask={moveTaskToQuadrant} />)
            ) : (
              <p className="text-white/60 italic text-lg text-center py-12 col-span-full">Sin tareas aquí</p>
            )}
          </div>
        </div>

        {/* Control wheel positioned at bottom-right */}
        <div className="absolute bottom-8 right-8 z-50 wheel-slide-animation">
          <ControlWheel autoRotate={false} onTaskCreated={loadTasks} />
        </div>
      </div>
    );
  }

  return (
    <div className="w-full min-h-screen flex flex-col items-center justify-center p-2 md:p-4 lg:p-6">
      
      {/* Marco de la Matriz Centrado */}
      <div className="relative flex flex-col items-center max-w-7xl w-full">
        
        {/* EJES SUPERIORES */}
        <div className="grid grid-cols-2 w-full pl-24 md:pl-28 mb-2 gap-2">
          <div className="font-bold text-center py-2 tracking-widest uppercase text-lg md:text-xl text-white/90 drop-shadow-lg" style={{ fontFamily: "'Mytype Script', serif" }}>
            URGENTE
          </div>
          <div className="font-bold text-center py-2 tracking-widest uppercase text-lg md:text-xl text-white/90 drop-shadow-lg" style={{ fontFamily: "'Mytype Script', serif" }}>
            NO URGENTE
          </div>
        </div>

        {/* CUERPO CON EJE LATERAL Y CUADRANTES */}
        <div className="flex w-full items-stretch">
          
          {/* EJES LATERALES */}
          <div className="flex flex-col justify-between w-20 md:w-24 mr-2 gap-2">
            <div className="flex-1 font-bold flex items-center justify-center tracking-widest uppercase text-lg md:text-xl text-white/90 drop-shadow-lg [writing-mode:vertical-lr] rotate-180" style={{ fontFamily: "'Mytype Script', serif" }}>
              IMPORTANTE
            </div>
            <div className="flex-1 font-bold flex items-center justify-center tracking-widest uppercase text-lg md:text-xl text-white/90 drop-shadow-lg [writing-mode:vertical-lr] rotate-180" style={{ fontFamily: "'Mytype Script', serif" }}>
              NO IMPORTANTE
            </div>
          </div>

          {/* MATRIZ DE CUADRANTES UNIDOS */}
          <div className="relative flex-1 grid grid-cols-2 rounded-[32px] overflow-hidden border-4 border-white/50 shadow-[0_0_30px_rgba(255,255,255,0.2)] backdrop-blur-xl">
            
            {/* Q1: Urgente e Importante */}
            <div
              onClick={() => handleQuadrantClick("urgent-important")}
              className="relative p-4 md:p-6 min-h-[200px] md:min-h-[250px] lg:min-h-[300px] bg-gradient-to-br from-rose-600/80 to-pink-700/80 border-r border-b border-white/20 animate-q-urgent cursor-pointer hover:opacity-90 transition-opacity"
            >
              <GeometricBackground variant="urgent" />
            </div>

            {/* Q2: Importante, No Urgente */}
            <div
              onClick={() => handleQuadrantClick("important-noturgent")}
              className="relative p-4 md:p-6 min-h-[200px] md:min-h-[250px] lg:min-h-[300px] bg-gradient-to-br from-blue-600/80 to-indigo-700/80 border-b border-white/20 animate-q-important cursor-pointer hover:opacity-90 transition-opacity"
            >
              <GeometricBackground variant="important" />
            </div>

            {/* Q3: Urgente, No Importante */}
            <div
              onClick={() => handleQuadrantClick("urgent-notimportant")}
              className="relative p-4 md:p-6 min-h-[200px] md:min-h-[250px] lg:min-h-[300px] bg-gradient-to-br from-amber-500/80 to-orange-600/80 border-r border-white/20 animate-q-eliminate cursor-pointer hover:opacity-90 transition-opacity"
            >
              <GeometricBackground variant="eliminate" />
            </div>

            {/* Q4: No Urgente, No Importante */}
            <div
              onClick={() => handleQuadrantClick("noturgent-notimportant")}
              className="relative p-4 md:p-6 min-h-[200px] md:min-h-[250px] lg:min-h-[300px] bg-gradient-to-br from-teal-500/80 to-emerald-700/80 animate-q-delegate cursor-pointer hover:opacity-90 transition-opacity"
            >
              <GeometricBackground variant="delegate" />
            </div>

            {/* RUEDA DE CONTROL CENTRAL */}
            <ControlWheel onTaskCreated={loadTasks} />

          </div>
        </div>

      </div>
    </div>
  );
};