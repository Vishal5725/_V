import { useEffect, useState } from 'react'
import { shopApi } from '../../services/api'
import { Modal, PageLoader, EmptyState, FormField, ConfirmDialog, TableWrapper, Th, Td } from '../../components/UI'
import toast from 'react-hot-toast'
import { Plus, Pencil, Trash2, Package, Search } from 'lucide-react'

const EMPTY = { name: '', rate: '', quantity: '', image_url: '', description: '', is_active: true }

export default function AdminItems() {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [search, setSearch] = useState('')
  const [modal, setModal] = useState(false)
  const [form, setForm] = useState(EMPTY)
  const [editId, setEditId] = useState(null)
  const [saving, setSaving] = useState(false)
  const [deleteTarget, setDeleteTarget] = useState(null)
  const [deleting, setDeleting] = useState(false)

  const load = () => shopApi.getItems({ search }).then(r => setItems(r.data.results ?? r.data)).finally(() => setLoading(false))
  useEffect(() => { load() }, [search])

  const openCreate = () => { setForm(EMPTY); setEditId(null); setModal(true) }
  const openEdit   = (item) => { setForm({ ...item, rate: String(item.rate) }); setEditId(item.id); setModal(true) }
  const closeModal = () => { setModal(false); setForm(EMPTY); setEditId(null) }

  const handleSave = async (e) => {
    e.preventDefault()
    if (!form.name || !form.rate) { toast.error('Name and rate are required'); return }
    setSaving(true)
    try {
      if (editId) {
        await shopApi.updateItem(editId, form)
        toast.success('Item updated')
      } else {
        await shopApi.createItem(form)
        toast.success('Item added')
      }
      closeModal()
      load()
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Failed to save')
    } finally {
      setSaving(false)
    }
  }

  const handleDelete = async () => {
    setDeleting(true)
    try {
      await shopApi.deleteItem(deleteTarget.id)
      toast.success('Item deleted')
      setDeleteTarget(null)
      load()
    } catch { toast.error('Failed to delete') }
    finally { setDeleting(false) }
  }

  const set = (k, v) => setForm(p => ({ ...p, [k]: v }))

  if (loading) return <PageLoader />

  return (
    <div className="space-y-5 max-w-5xl">
      <div className="flex items-center justify-between gap-4 flex-wrap">
        <div>
          <h1 className="text-xl font-bold text-slate-800">Items</h1>
          <p className="text-sm text-slate-400 mt-0.5">{items.length} items in inventory</p>
        </div>
        <button className="btn-primary" onClick={openCreate}><Plus className="w-4 h-4" />Add Item</button>
      </div>

      {/* Search */}
      <div className="relative max-w-sm">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
        <input
          className="input pl-9" placeholder="Search items…"
          value={search} onChange={e => setSearch(e.target.value)}
        />
      </div>

      {/* Table */}
      {items.length === 0
        ? <EmptyState icon={Package} title="No items yet" description="Add your first item to get started" action={<button className="btn-primary" onClick={openCreate}><Plus className="w-4 h-4" />Add Item</button>} />
        : (
          <div className="card !p-0 overflow-hidden">
            <TableWrapper>
              <thead>
                <tr>
                  <Th>Name</Th><Th>Rate (₹)</Th>
                  <Th>Qty</Th><Th>Status</Th><Th>Actions</Th>
                </tr>
              </thead>
              <tbody>
                {items.map(item => (
                  <tr key={item.id} className="hover:bg-slate-50/50">
                    <Td>
                      <p className="font-medium">{item.name}</p>
                      {item.description && <p className="text-xs text-slate-400 truncate max-w-xs">{item.description}</p>}
                    </Td>
                    <Td className="font-semibold">₹{Number(item.rate).toLocaleString('en-IN')}</Td>
                    <Td>{item.quantity}</Td>
                    <Td>
                      <span className={`badge ${item.is_active ? 'bg-green-100 text-green-700' : 'bg-slate-100 text-slate-500'}`}>
                        {item.is_active ? 'Active' : 'Inactive'}
                      </span>
                    </Td>
                    <Td>
                      <div className="flex items-center gap-2">
                        <button onClick={() => openEdit(item)} className="p-1.5 rounded-lg hover:bg-indigo-50 text-slate-400 hover:text-indigo-600 transition-colors"><Pencil className="w-3.5 h-3.5" /></button>
                        <button onClick={() => setDeleteTarget(item)} className="p-1.5 rounded-lg hover:bg-red-50 text-slate-400 hover:text-red-500 transition-colors"><Trash2 className="w-3.5 h-3.5" /></button>
                      </div>
                    </Td>
                  </tr>
                ))}
              </tbody>
            </TableWrapper>
          </div>
        )
      }

      {/* Create / Edit Modal */}
      <Modal open={modal} onClose={closeModal} title={editId ? 'Edit Item' : 'Add New Item'}>
        <form onSubmit={handleSave} className="space-y-4">
          <FormField label="Item Name *">
            <input className="input" value={form.name} onChange={e => set('name', e.target.value)} placeholder="e.g. Basmati Rice 5kg" />
          </FormField>
          <div className="grid grid-cols-2 gap-4">
            <FormField label="Rate (₹) *">
              <input className="input" type="number" min="0" step="0.01" value={form.rate} onChange={e => set('rate', e.target.value)} placeholder="0.00" />
            </FormField>
            <FormField label="Quantity">
              <input className="input" type="number" min="0" value={form.quantity} onChange={e => set('quantity', e.target.value)} placeholder="0" />
            </FormField>
          </div>
          <FormField label="Description">
            <textarea className="input h-20 resize-none" value={form.description} onChange={e => set('description', e.target.value)} placeholder="Optional…" />
          </FormField>
          <label className="flex items-center gap-2 cursor-pointer select-none">
            <input type="checkbox" className="rounded" checked={form.is_active} onChange={e => set('is_active', e.target.checked)} />
            <span className="text-sm text-slate-600">Active (visible to customers)</span>
          </label>
          <div className="flex gap-3 pt-2">
            <button type="button" className="btn-secondary flex-1" onClick={closeModal}>Cancel</button>
            <button type="submit" className="btn-primary flex-1" disabled={saving}>{saving ? 'Saving…' : (editId ? 'Save Changes' : 'Add Item')}</button>
          </div>
        </form>
      </Modal>

      <ConfirmDialog
        open={!!deleteTarget} onClose={() => setDeleteTarget(null)}
        onConfirm={handleDelete} loading={deleting}
        title="Delete Item"
        message={`Are you sure you want to delete "${deleteTarget?.name}"? This action cannot be undone.`}
      />
    </div>
  )
}
