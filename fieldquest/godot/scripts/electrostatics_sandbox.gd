extends Node3D

@onready var status_label: Label = $CanvasLayer/UI/StatusLabel

func _ready() -> void:
	status_label.text = "Cancel the Field: move negative charge so |E| at probe is below threshold."
