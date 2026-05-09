extends Node
class_name BackendClient

signal response_received(endpoint: String, data: Dictionary)
signal backend_status(online: bool)

@export var base_url := "http://127.0.0.1:8765"
var _http := HTTPRequest.new()
var _mock := MockBackend.new()
var _online := false

func _ready() -> void:
	add_child(_http)
	_http.request_completed.connect(_on_request_completed)
	health_check()

func health_check() -> void:
	_request_json("/health", {}, HTTPClient.METHOD_GET)

func vector_analyze(a: Array, b: Array) -> void: _request_json("/vector/analyze", {"a": a, "b": b})
func mechanics_acceleration(net_force: Array, mass: float) -> void: _request_json("/mechanics/acceleration", {"net_force": net_force, "mass": mass})
func energy_work_constant_force(force: Array, displacement: Array) -> void: _request_json("/energy/work_constant_force", {"force": force, "displacement": displacement})
func electrostatics_probe(charges: Array, position: Array) -> void: _request_json("/electrostatics/probe", {"charges": charges, "position": position, "k": 1.0, "softening": 0.05})
func electrostatics_sample_grid(charges: Array, grid_min: Array, grid_max: Array, shape: Array) -> void: _request_json("/electrostatics/sample_grid", {"charges": charges, "grid_min": grid_min, "grid_max": grid_max, "shape": shape, "k": 1.0, "softening": 0.05})
func check_vector_target(a: Array, b: Array, target: Array, tolerance: float) -> void: _request_json("/puzzles/check_vector_target", {"a": a, "b": b, "target": target, "tolerance": tolerance})
func check_field_below_threshold(charges: Array, position: Array, threshold: float) -> void: _request_json("/puzzles/check_field_below_threshold", {"charges": charges, "position": position, "threshold": threshold, "k": 1.0, "softening": 0.05})

func _request_json(path: String, payload: Dictionary, method: int = HTTPClient.METHOD_POST) -> void:
	var headers := ["Content-Type: application/json"]
	var body := "" if method == HTTPClient.METHOD_GET else JSON.stringify(payload)
	var err := _http.request(base_url + path, headers, method, body)
	if err != OK:
		_online = false
		backend_status.emit(false)

func _on_request_completed(_result: int, response_code: int, _headers: PackedStringArray, body: PackedByteArray) -> void:
	_online = response_code >= 200 and response_code < 300
	backend_status.emit(_online)
	var txt := body.get_string_from_utf8()
	var parsed = JSON.parse_string(txt)
	if typeof(parsed) == TYPE_DICTIONARY:
		response_received.emit("", parsed)
