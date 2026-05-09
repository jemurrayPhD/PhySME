extends Node3D

@onready var status_label: Label = $CanvasLayer/UI/StatusLabel
@onready var next_button: Button = $CanvasLayer/UI/Controls/NextLesson
@onready var menu_button: Button = $CanvasLayer/UI/Controls/BackToMenu

var lessons: Array[String] = ["vectors", "newton", "energy"]
var lesson_index := 0

func _ready() -> void:
	next_button.pressed.connect(_on_next_lesson_pressed)
	menu_button.pressed.connect(_on_back_to_menu_pressed)
	_update_text()

func set_lesson(id: String) -> void:
	var idx := lessons.find(id)
	if idx != -1:
		lesson_index = idx
	_update_text()

func _on_next_lesson_pressed() -> void:
	lesson_index = (lesson_index + 1) % lessons.size()
	_update_text()

func _on_back_to_menu_pressed() -> void:
	var err := get_tree().change_scene_to_file("res://scenes/Main.tscn")
	if err != OK:
		push_error("Failed to return to main menu: %s" % err)

func _update_text() -> void:
	match lessons[lesson_index]:
		"vectors":
			status_label.text = "Vector lesson objective: make R=A+B match target."
		"newton":
			status_label.text = "Newton lesson objective: match target acceleration."
		_:
			status_label.text = "Work/Energy objective: match target W = F·d."
