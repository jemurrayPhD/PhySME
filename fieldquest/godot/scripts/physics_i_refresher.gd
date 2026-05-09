extends Node3D

@onready var status_label: Label = $CanvasLayer/UI/StatusLabel
var lesson := "vectors"

func _ready() -> void:
	_update_text()

func set_lesson(id: String) -> void:
	lesson = id
	_update_text()

func _update_text() -> void:
	if lesson == "vectors":
		status_label.text = "Vector lesson objective: make R=A+B match target."
	elif lesson == "newton":
		status_label.text = "Newton lesson objective: match target acceleration."
	else:
		status_label.text = "Work/Energy objective: match target W = F·d."
