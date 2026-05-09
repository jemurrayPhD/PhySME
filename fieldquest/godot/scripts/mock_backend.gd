extends RefCounted
class_name MockBackend

func vector_add(a: Vector3, b: Vector3) -> Vector3:
	return a + b

func dot(a: Vector3, b: Vector3) -> float:
	return a.dot(b)

func magnitude(a: Vector3) -> float:
	return a.length()

func work(force: Vector3, displacement: Vector3) -> float:
	return force.dot(displacement)

func electric_field(charges: Array, position: Vector3, k: float = 1.0, softening: float = 0.05) -> Vector3:
	var e := Vector3.ZERO
	for c in charges:
		var r: Vector3 = position - c.position
		var r2 := r.length_squared() + softening * softening
		e += k * c.q * r / pow(r2, 1.5)
	return e
