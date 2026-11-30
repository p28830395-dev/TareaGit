import React, { useState, useEffect } from 'react';

const API_URL = "http://localhost:5000/api/herramientas";

export default function App() {
  const [herramientas, setHerramientas] = useState([]);
  const [form, setForm] = useState({ dominio: '', aplicacion: '', estado: '' });
  const [editId, setEditId] = useState(null);

  const cargarHerramientas = async () => {
    try {
      const res = await fetch(API_URL);
      const data = await res.json();
      setHerramientas(data);
    } catch (error) {
      console.error("Error al conectar con la API:", error);
    }
  };

  useEffect(() => {
    cargarHerramientas();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const method = editId ? 'PUT' : 'POST';
    const url = editId ? `${API_URL}/${editId}` : API_URL;

    await fetch(url, {
      method,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form)
    });

    setForm({ dominio: '', aplicacion: '', estado: '' });
    setEditId(null);
    cargarHerramientas();
  };

  const handleEdit = (h) => {
    setEditId(h.id);
    setForm({ dominio: h.dominio, aplicacion: h.aplicacion, estado: h.estado });
  };

  const handleDelete = async (id) => {
    if (window.confirm("¿Estás seguro de querer borrar esta herramienta?")) {
      await fetch(`${API_URL}/${id}`, { method: 'DELETE' });
      cargarHerramientas();
    }
  };

  return (
    <div style={{ fontFamily: 'system-ui, sans-serif', maxWidth: '900px', margin: '40px auto', padding: '0 20px', color: '#333' }}>
      <header style={{ marginBottom: '30px', borderBottom: '2px solid #eaeaea', paddingBottom: '15px' }}>
        <h1 style={{ margin: 0, color: '#111' }}>Herramientas Eixoinnova</h1>
        <p style={{ margin: '5px 0 0', color: '#666' }}>Gestión moderna con React y Flask (API REST)</p>
      </header>

      {/* Formulario de Creación / Edición */}
      <div style={{ background: '#f9f9f9', border: '1px solid #ddd', padding: '20px', borderRadius: '8px', marginBottom: '30px' }}>
        <h3 style={{ marginTop: 0 }}>{editId ? `Editando Herramienta (ID: ${editId})` : "Añadir Nueva Herramienta"}</h3>
        <form onSubmit={handleSubmit} style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr auto', gap: '10px', alignItems: 'end' }}>
          <div>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 'bold', marginBottom: '5px' }}>Dominio</label>
            <input 
              type="text" placeholder="Ej. eixoinnova.com" value={form.dominio} 
              onChange={e => setForm({...form, dominio: e.target.value})} required
              style={{ width: '100%', padding: '8px', boxSizing: 'border-box', border: '1px solid #ccc', borderRadius: '4px' }}
            />
          </div>
          <div>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 'bold', marginBottom: '5px' }}>Aplicación</label>
            <input 
              type="text" placeholder="Ej. Panel Principal" value={form.aplicacion} 
              onChange={e => setForm({...form, aplicacion: e.target.value})} required
              style={{ width: '100%', padding: '8px', boxSizing: 'border-box', border: '1px solid #ccc', borderRadius: '4px' }}
            />
          </div>
          <div>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 'bold', marginBottom: '5px' }}>Estado</label>
            <input 
              type="text" placeholder="Ej. Activo" value={form.estado} 
              onChange={e => setForm({...form, estado: e.target.value})} required
              style={{ width: '100%', padding: '8px', boxSizing: 'border-box', border: '1px solid #ccc', borderRadius: '4px' }}
            />
          </div>
          <button type="submit" style={{ background: '#007bff', color: 'white', border: 'none', padding: '9px 20px', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold' }}>
            {editId ? "Actualizar" : "Insertar"}
          </button>
        </form>
        {editId && (
          <button onClick={() => { setEditId(null); setForm({ dominio: '', aplicacion: '', estado: '' }); }} style={{ background: 'none', border: 'none', color: '#007bff', cursor: 'pointer', marginTop: '10px', padding: 0, textDecoration: 'underline' }}>
            Cancelar edición
          </button>
        )}
      </div>

      {/* Tabla de Registros */}
      <table style={{ width: '100%', borderCollapse: 'collapse', background: 'white', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
        <thead>
          <tr style={{ background: '#f4f4f4', textAlign: 'left', borderBottom: '2px solid #ddd' }}>
            <th style={{ padding: '12px' }}>ID</th>
            <th style={{ padding: '12px' }}>Dominio</th>
            <th style={{ padding: '12px' }}>Aplicación</th>
            <th style={{ padding: '12px' }}>Estado</th>
            <th style={{ padding: '12px' }}>Última Modificación</th>
            <th style={{ padding: '12px', textAlign: 'center' }}>Acciones</th>
          </tr>
        </thead>
        <tbody>
          {herramientas.length === 0 ? (
            <tr>
              <td colSpan="6" style={{ padding: '20px', textAlign: 'center', color: '#777' }}>No hay herramientas registradas.</td>
            </tr>
          ) : (
            herramientas.map(h => (
              <tr key={h.id} style={{ borderBottom: '1px solid #eee' }}>
                <td style={{ padding: '12px' }}>{h.id}</td>
                <td style={{ padding: '12px' }}>{h.dominio}</td>
                <td style={{ padding: '12px' }}>{h.aplicacion}</td>
                <td style={{ padding: '12px' }}>{h.estado}</td>
                <td style={{ padding: '12px', color: '#666', fontSize: '13px' }}>{h.ultima_modificacion}</td>
                <td style={{ padding: '12px', textAlign: 'center' }}>
                  <button onClick={() => handleEdit(h)} style={{ background: '#ffc107', border: 'none', padding: '5px 10px', borderRadius: '4px', cursor: 'pointer', marginRight: '5px', fontWeight: 'bold' }}>Editar</button>
                  <button onClick={() => handleDelete(h.id)} style={{ background: '#dc3545', color: 'white', border: 'none', padding: '5px 10px', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold' }}>Borrar</button>
                </td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}
