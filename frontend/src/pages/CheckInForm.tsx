import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { ArrowLeft, CheckCircle2 } from 'lucide-react'
import { Link } from 'react-router-dom'
import api from '../lib/axios'

interface Vehicle {
  id: number
  plate: string
  model: string
  brand: string
}

export default function CheckInForm() {
  const navigate = useNavigate()
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [formData, setFormData] = useState({
    vehicle_id: '',
    departure_km: '',
    departure_fuel: '1/2',
    destination: '',
    departure_notes: ''
  })

  const { data: vehicles, isLoading: loadingVehicles } = useQuery({
    queryKey: ['vehicles'],
    queryFn: async () => {
      const res = await api.get('/vehicles/')
      return res.data as Vehicle[]
    }
  })

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsSubmitting(true)
    try {
      await api.post('/checkins/', {
        ...formData,
        vehicle_id: parseInt(formData.vehicle_id),
        departure_km: parseFloat(formData.departure_km)
      })
      navigate('/checkins')
    } catch (error) {
      console.error(error)
      alert('Erro ao criar check-in. Verifique os dados.')
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <div className="max-w-2xl mx-auto animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div className="mb-6">
        <Link to="/checkins" className="inline-flex items-center text-sm text-gray-400 hover:text-white transition-colors mb-4">
          <ArrowLeft className="w-4 h-4 mr-1" />
          Voltar para lista
        </Link>
        <h1 className="text-2xl font-bold text-white">Nova Saída (Check-in)</h1>
        <p className="text-gray-400 text-sm mt-1">Registre a saída de um veículo da base.</p>
      </div>

      <div className="bg-gray-900 border border-gray-800 rounded-2xl overflow-hidden shadow-xl">
        <div className="h-1 bg-gradient-to-r from-aldebaran-blue to-blue-400"></div>
        <form onSubmit={handleSubmit} className="p-6 sm:p-8 space-y-6">
          
          <div className="space-y-4">
            <h3 className="text-lg font-medium text-white border-b border-gray-800 pb-2">Veículo e Destino</h3>
            
            <div className="grid grid-cols-1 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-400 mb-2">Veículo *</label>
                <select 
                  className="input-field" 
                  required
                  value={formData.vehicle_id}
                  onChange={e => setFormData({...formData, vehicle_id: e.target.value})}
                  disabled={loadingVehicles}
                >
                  <option value="">Selecione o veículo...</option>
                  {vehicles?.map(v => (
                    <option key={v.id} value={v.id}>{v.plate} - {v.brand} {v.model}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-400 mb-2">Destino / Rota *</label>
                <input 
                  type="text" 
                  className="input-field" 
                  placeholder="Ex: Entrega Cliente X, Centro SP"
                  required
                  value={formData.destination}
                  onChange={e => setFormData({...formData, destination: e.target.value})}
                />
              </div>
            </div>
          </div>

          <div className="space-y-4 pt-4">
            <h3 className="text-lg font-medium text-white border-b border-gray-800 pb-2">Condições Iniciais</h3>
            
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-medium text-gray-400 mb-2">Quilometragem Inicial (km) *</label>
                <input 
                  type="number" 
                  step="0.1"
                  className="input-field font-mono" 
                  placeholder="0.0"
                  required
                  value={formData.departure_km}
                  onChange={e => setFormData({...formData, departure_km: e.target.value})}
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-400 mb-2">Nível de Combustível *</label>
                <select 
                  className="input-field"
                  required
                  value={formData.departure_fuel}
                  onChange={e => setFormData({...formData, departure_fuel: e.target.value})}
                >
                  <option value="Reserva">Reserva</option>
                  <option value="1/4">1/4 Tanque</option>
                  <option value="1/2">1/2 Tanque</option>
                  <option value="3/4">3/4 Tanque</option>
                  <option value="Cheio">Tanque Cheio</option>
                </select>
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-400 mb-2">Avarias / Observações</label>
              <textarea 
                className="input-field min-h-[100px] resize-y" 
                placeholder="Descreva arranhões, problemas visíveis ou anotações importantes antes da saída..."
                value={formData.departure_notes}
                onChange={e => setFormData({...formData, departure_notes: e.target.value})}
              ></textarea>
            </div>
          </div>

          <div className="pt-6 mt-6 border-t border-gray-800 flex justify-end">
            <button 
              type="submit" 
              className="btn-primary inline-flex items-center px-6"
              disabled={isSubmitting}
            >
              {isSubmitting ? (
                 <div className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full animate-spin mr-2"></div>
              ) : (
                <CheckCircle2 className="w-5 h-5 mr-2" />
              )}
              Registrar Saída
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
