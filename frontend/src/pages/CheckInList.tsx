import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { Plus, Clock, MapPin, ChevronRight, Fuel } from 'lucide-react'
import api from '../lib/axios'

interface CheckIn {
  id: number
  vehicle_id: number
  departure_time: string
  return_time: string | null
  destination: string
  departure_km: number
  departure_fuel: string
}

export default function CheckInList() {
  const { data: checkins, isLoading } = useQuery({
    queryKey: ['checkins'],
    queryFn: async () => {
      const res = await api.get('/checkins/')
      return res.data as CheckIn[]
    }
  })

  return (
    <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h1 className="text-2xl font-bold text-white">Meus Check-ins</h1>
          <p className="text-gray-400 text-sm mt-1">Gerencie as saídas e retornos de veículos da frota.</p>
        </div>
        <Link 
          to="/checkins/new" 
          className="btn-primary flex items-center shrink-0 shadow-lg shadow-aldebaran-blue/20"
        >
          <Plus className="w-5 h-5 mr-2" />
          Novo Check-in
        </Link>
      </div>

      {isLoading ? (
        <div className="flex justify-center py-12">
          <div className="w-8 h-8 border-2 border-aldebaran-blue border-t-transparent rounded-full animate-spin"></div>
        </div>
      ) : checkins?.length === 0 ? (
        <div className="bg-gray-900 border border-gray-800 rounded-2xl p-12 text-center">
          <div className="w-16 h-16 bg-gray-800 rounded-full flex items-center justify-center mx-auto mb-4">
            <Clock className="w-8 h-8 text-gray-500" />
          </div>
          <h3 className="text-lg font-medium text-white mb-2">Nenhum check-in encontrado</h3>
          <p className="text-gray-400 mb-6 max-w-sm mx-auto">Você ainda não registrou nenhuma saída de veículo. Clique no botão acima para começar.</p>
          <Link to="/checkins/new" className="text-aldebaran-blue hover:text-blue-400 font-medium transition-colors">
            Registrar primeira saída &rarr;
          </Link>
        </div>
      ) : (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {checkins?.map((checkin) => (
            <div 
              key={checkin.id} 
              className="bg-gray-900 border border-gray-800 hover:border-gray-700 rounded-2xl p-5 transition-all hover:shadow-xl hover:-translate-y-1 group"
            >
              <div className="flex justify-between items-start mb-4">
                <span className={`px-2.5 py-1 rounded-md text-xs font-medium border ${
                  checkin.return_time 
                    ? 'bg-green-500/10 text-green-400 border-green-500/20' 
                    : 'bg-aldebaran-blue/10 text-aldebaran-blue border-aldebaran-blue/20'
                }`}>
                  {checkin.return_time ? 'Concluído' : 'Em uso'}
                </span>
                <span className="text-xs text-gray-500 font-mono">#{checkin.id.toString().padStart(4, '0')}</span>
              </div>
              
              <div className="space-y-3 mb-6">
                <div className="flex items-start text-sm">
                  <MapPin className="w-4 h-4 text-gray-500 mr-2 shrink-0 mt-0.5" />
                  <span className="text-gray-300 line-clamp-1" title={checkin.destination}>
                    {checkin.destination}
                  </span>
                </div>
                <div className="flex items-center text-sm">
                  <Clock className="w-4 h-4 text-gray-500 mr-2 shrink-0" />
                  <span className="text-gray-400">
                    {new Date(checkin.departure_time).toLocaleString('pt-BR')}
                  </span>
                </div>
                <div className="flex items-center text-sm">
                  <Fuel className="w-4 h-4 text-gray-500 mr-2 shrink-0" />
                  <span className="text-gray-400">
                    Nível: {checkin.departure_fuel}
                  </span>
                </div>
              </div>
              
              <Link 
                to={`/checkins/${checkin.id}`}
                className="flex items-center text-sm font-medium text-gray-400 group-hover:text-white transition-colors"
              >
                Ver detalhes
                <ChevronRight className="w-4 h-4 ml-1 group-hover:translate-x-1 transition-transform" />
              </Link>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
