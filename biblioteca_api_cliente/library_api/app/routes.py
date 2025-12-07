from flask import Blueprint, jsonify, request
from .extensions import db
from .models import Book

api = Blueprint("api", __name__)

def bad_request(message, details=None):
    payload = {"error": "bad_request", "message": message}
    if details:
        payload["details"] = details
    return jsonify(payload), 400

def not_found(message="Recurso no encontrado"):
    return jsonify({"error": "not_found", "message": message}), 404

def validate_book_payload(payload, partial=False):
    """
    partial=False -> requiere title y author (POST)
    partial=True  -> permite campos opcionales (PUT)
    """
    if not isinstance(payload, dict):
        return False, {"payload": "Debe ser un JSON objeto (dict)"}

    allowed = {"title", "author", "year", "isbn", "description"}
    extra = set(payload.keys()) - allowed
    if extra:
        return False, {"unknown_fields": sorted(list(extra))}

    errors = {}
    if not partial:
        if not (payload.get("title") or "").strip():
            errors["title"] = "Requerido"
        if not (payload.get("author") or "").strip():
            errors["author"] = "Requerido"

    if "year" in payload and payload["year"] is not None:
        if not isinstance(payload["year"], int):
            errors["year"] = "Debe ser entero"

    return (len(errors) == 0), (errors if errors else None)

@api.get("/health")
def health():
    return jsonify({"status": "ok"}), 200

@api.get("/books")
def get_books():
    books = Book.query.order_by(Book.id.desc()).all()
    return jsonify([b.to_dict() for b in books]), 200

@api.get("/books/<int:book_id>")
def get_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return not_found("Libro no encontrado")
    return jsonify(book.to_dict()), 200

@api.post("/books")
def create_book():
    payload = request.get_json(silent=True)
    ok, errors = validate_book_payload(payload, partial=False)
    if not ok:
        return bad_request("Datos inválidos", errors)

    book = Book(
        title=payload["title"].strip(),
        author=payload["author"].strip(),
        year=payload.get("year"),
        isbn=(payload.get("isbn") or None),
        description=(payload.get("description") or None),
    )
    db.session.add(book)
    db.session.commit()
    return jsonify(book.to_dict()), 201

@api.put("/books/<int:book_id>")
def update_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return not_found("Libro no encontrado")

    payload = request.get_json(silent=True)
    ok, errors = validate_book_payload(payload, partial=True)
    if not ok:
        return bad_request("Datos inválidos", errors)

    if "title" in payload and (payload["title"] or "").strip():
        book.title = payload["title"].strip()
    if "author" in payload and (payload["author"] or "").strip():
        book.author = payload["author"].strip()
    if "year" in payload:
        book.year = payload["year"]
    if "isbn" in payload:
        book.isbn = payload["isbn"] or None
    if "description" in payload:
        book.description = payload["description"] or None

    db.session.commit()
    return jsonify(book.to_dict()), 200

@api.delete("/books/<int:book_id>")
def delete_book(book_id):
    book = Book.query.get(book_id)
    if not book:
        return not_found("Libro no encontrado")

    db.session.delete(book)
    db.session.commit()
    return jsonify({"message": "Libro eliminado", "id": book_id}), 200
