extends Control

@onready var physics_button: Button = $VBoxContainer/PhysicsI
@onready var electro_button: Button = $VBoxContainer/Electro

func _ready() -> void:
	physics_button.pressed.connect(_on_physics_i_pressed)
	electro_button.pressed.connect(_on_electro_pressed)

func _on_physics_i_pressed() -> void:
	var err := get_tree().change_scene_to_file("res://scenes/modules/PhysicsIRefresher.tscn")
	if err != OK:
		push_error("Failed to load Physics I scene: %s" % err)

func _on_electro_pressed() -> void:
	var err := get_tree().change_scene_to_file("res://scenes/modules/ElectrostaticsSandbox.tscn")
	if err != OK:
		push_error("Failed to load Electrostatics scene: %s" % err)
