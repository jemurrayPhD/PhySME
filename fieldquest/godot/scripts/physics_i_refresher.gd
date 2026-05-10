extends Node3D

@onready var status_label: Label = $CanvasLayer/UI/StatusLabel
@onready var next_button: Button = $CanvasLayer/UI/Controls/NextLesson
@onready var menu_button: Button = $CanvasLayer/UI/Controls/BackToMenu
@onready var check_button: Button = $CanvasLayer/UI/Controls/CheckAnswer
@onready var feedback_label: Label = $CanvasLayer/UI/FeedbackLabel
@onready var ax_input: SpinBox = $CanvasLayer/UI/Inputs/Ax
@onready var ay_input: SpinBox = $CanvasLayer/UI/Inputs/Ay
@onready var bx_input: SpinBox = $CanvasLayer/UI/Inputs/Bx
@onready var by_input: SpinBox = $CanvasLayer/UI/Inputs/By

var lessons: Array[String] = ["vectors", "newton", "energy"]
var lesson_index := 0
var target_vector := Vector2(5, 3)

func _ready() -> void:
	next_button.pressed.connect(_on_next_lesson_pressed)
	menu_button.pressed.connect(_on_back_to_menu_pressed)
	check_button.pressed.connect(_on_check_answer_pressed)
	_configure_inputs()
	_update_text()

func _configure_inputs() -> void:
	for input in [ax_input, ay_input, bx_input, by_input]:
		input.min_value = -10
		input.max_value = 10
		input.step = 1

func _on_check_answer_pressed() -> void:
	if lessons[lesson_index] != "vectors":
		feedback_label.text = "Vector input challenge only applies to the vectors lesson."
		return

	var sum := Vector2(ax_input.value + bx_input.value, ay_input.value + by_input.value)
	var error := sum.distance_to(target_vector)
	if error <= 0.1:
		feedback_label.text = "Success! R=(%.0f, %.0f) matches target." % [sum.x, sum.y]
	else:
		feedback_label.text = "Not yet. Current R=(%.0f, %.0f), target is (%.0f, %.0f)." % [sum.x, sum.y, target_vector.x, target_vector.y]

func _on_next_lesson_pressed() -> void:
	lesson_index = (lesson_index + 1) % lessons.size()
	_update_text()

func _on_back_to_menu_pressed() -> void:
	var err := get_tree().change_scene_to_file("res://scenes/Main.tscn")
	if err != OK:
		push_error("Failed to return to main menu: %s" % err)

func _update_text() -> void:
	feedback_label.text = ""
	match lessons[lesson_index]:
		"vectors":
			status_label.text = "Vector objective: choose A and B so R=A+B equals target (5, 3)."
			_set_inputs_enabled(true)
		"newton":
			status_label.text = "Newton objective: coming next, tune force and mass to match acceleration."
			_set_inputs_enabled(false)
		_:
			status_label.text = "Work/Energy objective: coming next, match target work W = F·d."
			_set_inputs_enabled(false)

func _set_inputs_enabled(enabled: bool) -> void:
	for input in [ax_input, ay_input, bx_input, by_input]:
		input.editable = enabled
	check_button.disabled = not enabled
