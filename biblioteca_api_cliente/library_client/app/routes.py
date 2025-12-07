from flask import Blueprint, render_template, redirect, url_for, request, flash, current_app
from .services import api_request, ApiError

bp = Blueprint("web", __name__)

@bp.get("/")
def index():
    try:
        data, _ = api_request(
            "GET",
            f"{current_app.config['API_BASE_URL']}/books",
            timeout=current_app.config["REQUEST_TIMEOUT"],
        )
        books = data if isinstance(data, list) else []
        return render_template("index.html", books=books)
    except ApiError as e:
        return render_template("error.html", title="No se pudo cargar la biblioteca", error=str(e), status=e.status_code), 502

@bp.get("/books/<int:book_id>")
def detail(book_id):
    try:
        book, _ = api_request(
            "GET",
            f"{current_app.config['API_BASE_URL']}/books/{book_id}",
            timeout=current_app.config["REQUEST_TIMEOUT"],
        )
        return render_template("detail.html", book=book)
    except ApiError as e:
        if e.status_code == 404:
            flash("Ese libro no existe (404).", "error")
            return redirect(url_for("web.index"))
        return render_template("error.html", title="Error consultando el libro", error=str(e), status=e.status_code), 502

@bp.get("/new")
def new_book_form():
    return render_template("form.html", mode="create", book={})

@bp.post("/new")
def create_book():
    payload = {
        "title": request.form.get("title", "").strip(),
        "author": request.form.get("author", "").strip(),
        "year": int(request.form["year"]) if request.form.get("year", "").strip().isdigit() else None,
        "isbn": request.form.get("isbn", "").strip() or None,
        "description": request.form.get("description", "").strip() or None,
    }

    if not payload["title"] or not payload["author"]:
        flash("Título y autor son obligatorios.", "error")
        return render_template("form.html", mode="create", book=payload), 400

    try:
        book, _ = api_request(
            "POST",
            f"{current_app.config['API_BASE_URL']}/books",
            timeout=current_app.config["REQUEST_TIMEOUT"],
            json=payload,
        )
        flash(f"✅ Libro agregado: {book.get('title')}", "success")
        return redirect(url_for("web.index")), 302
    except ApiError as e:
        flash(f"❌ No se pudo agregar: {e}", "error")
        return render_template("form.html", mode="create", book=payload), 502

@bp.get("/books/<int:book_id>/edit")
def edit_form(book_id):
    try:
        book, _ = api_request(
            "GET",
            f"{current_app.config['API_BASE_URL']}/books/{book_id}",
            timeout=current_app.config["REQUEST_TIMEOUT"],
        )
        return render_template("form.html", mode="edit", book=book)
    except ApiError as e:
        flash(f"No se pudo cargar el libro para editar: {e}", "error")
        return redirect(url_for("web.index"))

@bp.post("/books/<int:book_id>/edit")
def edit_book(book_id):
    payload = {
        "title": request.form.get("title", "").strip(),
        "author": request.form.get("author", "").strip(),
        "year": int(request.form["year"]) if request.form.get("year", "").strip().isdigit() else None,
        "isbn": request.form.get("isbn", "").strip() or None,
        "description": request.form.get("description", "").strip() or None,
    }

    if not payload["title"] or not payload["author"]:
        flash("Título y autor son obligatorios.", "error")
        return render_template("form.html", mode="edit", book={"id": book_id, **payload}), 400

    try:
        book, _ = api_request(
            "PUT",
            f"{current_app.config['API_BASE_URL']}/books/{book_id}",
            timeout=current_app.config["REQUEST_TIMEOUT"],
            json=payload,
        )
        flash(f"✅ Libro actualizado: {book.get('title')}", "success")
        return redirect(url_for("web.detail", book_id=book_id))
    except ApiError as e:
        flash(f"❌ No se pudo actualizar: {e}", "error")
        return render_template("form.html", mode="edit", book={"id": book_id, **payload}), 502

@bp.post("/books/<int:book_id>/delete")
def delete_book(book_id):
    try:
        data, _ = api_request(
            "DELETE",
            f"{current_app.config['API_BASE_URL']}/books/{book_id}",
            timeout=current_app.config["REQUEST_TIMEOUT"],
        )
        flash(f"🗑️ {data.get('message','Libro eliminado')}", "success")
    except ApiError as e:
        flash(f"❌ No se pudo eliminar: {e}", "error")
    return redirect(url_for("web.index"))
