extends Control

func _on_physics_i_pressed() -> void:
	get_tree().change_scene_to_file("res://scenes/modules/PhysicsIRefresher.tscn")

func _on_electro_pressed() -> void:
	get_tree().change_scene_to_file("res://scenes/modules/ElectrostaticsSandbox.tscn")
