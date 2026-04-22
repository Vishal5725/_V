import { useEffect, useState } from 'react'
import { authApi } from '../../services/api'
import { Modal, PageLoader, EmptyState, FormField, ConfirmDialog, TableWrapper, Th, Td } from '../../components/UI'
import toast from 'react-hot-toast'
import { Plus, Pencil, Trash2, Users } from 'lucide-react'
import { format } from 'date-fns'

const EMPTY = { username: '', first_name: '', last_name: '', phone_number: '', password: '' }

export default function AdminCustomers() {
  const [customers, setCustomers] = useState([])
  const [loading, setLoading] = useState(true)
  const [modal, setModal] = useState(false)
  const [form, setForm] = useState(EMPTY)
  const [editId, setEditId] = useState(null)
  const [saving, setSaving] = useState(false)
  const [deleteTarget, setDeleteTarget] = useState(null)
  const [deleting, setDeleting] = useState(false)

  const load = () => authApi.getCustomers().then(r => setCustomers(r.data.results ?? r.data)).finally(() => setLoading(false))
  useEffect(() => { load() }, [])

  const openCreate = () => { setForm(EMPTY); setEditId(null); setModal(true) }
  const openEdit   = (c) => { setForm({ ...c, password: '' }); setEditId(c.id); setModal(true) }
  const closeModal = () => { setModal(false); setForm(EMPTY); setEditId(null) }

  const handleSave = async (e) => {
    e.preventDefault()
    if (!form.username) { toast.error('Username is required'); return }
    if (!editId && !form.password) { toast.error('Password is required for new customers'); return }
    setSaving(true)
    const payload = { ...form }
    if (editId && !payload.password) delete payload.password
    try {
      if (editId) {
        await authApi.updateCustomer(editId, payload)
        toast.success('Customer updated')
      } else {
        await authApi.createCustomer(payload)
        toast.success('Customer created')
      }
      closeModal(); load()
    } catch (err) {
      const errs = err.response?.data
      const msg = errs ? Object.values(errs).flat().join(' ') : 'Failed to save'
      toast.error(msg)
    } finally { setSaving(false) }
  }

  const handleDelete = async () => {
    setDeleting(true)
    try {
      await authApi.deleteCustomer(deleteTarget.id)
      toast.success('Customer removed')
      setDeleteTarget(null); load()
    } catch { toast.error('Failed to delete') }
    finally { setDeleting(false) }
  }

  const set = (k, v) => setForm(p => ({ ...p, [k]: v }))

  if (loading) return <PageLoader />

  return (
    <div className="space-y-5 max-w-5xl">
      <div className="flex items-center justify-between gap-4 flex-wrap">
        <div>
          <h1 className="text-xl font-bold text-slate-800">Customers</h1>
          <p className="text-sm text-slate-400 mt-0.5">{customers.length} registered customers</p>
        </div>
        <button className="btn-primary" onClick={openCreate}><Plus className="w-4 h-4" />Add Customer</button>
      </div>

      {customers.length === 0
        ? <EmptyState icon={Users} title="No customers yet" description="Add customers to start managing borrows"
            action={<button className="btn-primary" onClick={openCreate}><Plus className="w-4 h-4" />Add Customer</button>} />
        : (
          <div className="card !p-0 overflow-hidden">
            <TableWrapper>
              <thead>
                <tr><Th>Name</Th><Th>Username</Th><Th>Phone</Th><Th>Joined</Th><Th>Actions</Th></tr>
              </thead>
              <tbody>
                {customers.map(c => (
                  <tr key={c.id} className="hover:bg-slate-50/50">
                    <Td className="font-medium">{c.first_name} {c.last_name}</Td>
                    <Td className="text-slate-500">@{c.username}</Td>
                    <Td>{c.phone_number || <span className="text-slate-300">—</span>}</Td>
                    <Td className="text-xs text-slate-400">{c.date_joined ? format(new Date(c.date_joined), 'dd MMM yyyy') : '—'}</Td>
                    <Td>
                      <div className="flex items-center gap-2">
                        <button onClick={() => openEdit(c)} className="p-1.5 rounded-lg hover:bg-indigo-50 text-slate-400 hover:text-indigo-600 transition-colors"><Pencil className="w-3.5 h-3.5" /></button>
                        <button onClick={() => setDeleteTarget(c)} className="p-1.5 rounded-lg hover:bg-red-50 text-slate-400 hover:text-red-500 transition-colors"><Trash2 className="w-3.5 h-3.5" /></button>
                      </div>
                    </Td>
                  </tr>
                ))}
              </tbody>
            </TableWrapper>
          </div>
        )
      }

      <Modal open={modal} onClose={closeModal} title={editId ? 'Edit Customer' : 'Add Customer'}>
        <form onSubmit={handleSave} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <FormField label="First Name"><input className="input" value={form.first_name} onChange={e => set('first_name', e.target.value)} placeholder="Ramesh" /></FormField>
            <FormField label="Last Name"><input className="input" value={form.last_name} onChange={e => set('last_name', e.target.value)} placeholder="Sharma" /></FormField>
          </div>
          <FormField label="Username *"><input className="input" value={form.username} onChange={e => set('username', e.target.value)} placeholder="ramesh_sharma" /></FormField>
          <FormField label="Phone Number">
            <input className="input" type="tel" value={form.phone_number} onChange={e => set('phone_number', e.target.value)} placeholder="+91XXXXXXXXXX" />
          </FormField>
          <FormField label={editId ? 'New Password (leave blank to keep)' : 'Password *'}>
            <input className="input" type="password" value={form.password} onChange={e => set('password', e.target.value)} placeholder={editId ? '••••••••' : 'Min 6 chars'} />
          </FormField>
          <div className="flex gap-3 pt-2">
            <button type="button" className="btn-secondary flex-1" onClick={closeModal}>Cancel</button>
            <button type="submit" className="btn-primary flex-1" disabled={saving}>{saving ? 'Saving…' : (editId ? 'Save Changes' : 'Create Customer')}</button>
          </div>
        </form>
      </Modal>

      <ConfirmDialog
        open={!!deleteTarget} onClose={() => setDeleteTarget(null)}
        onConfirm={handleDelete} loading={deleting}
        title="Remove Customer"
        message={`Remove "${deleteTarget?.username}"? All their borrow entries will also be deleted.`}
      />
    </div>
  )
}
