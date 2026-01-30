// Exercício 1
db.database_logs.find().sort({ duration_ms: 1 }).limit(10)

// Exercício 1.1
db.database_logs.aggregate([
    { $sort: { duration_ms: -1 } },
    { $limit: 100 },
    { $match: { query_type: 'SELECT' } },
    {
        $group: {
            _id: null,
            average_duration_ms: { $avg: "$duration_ms" }
        }
    }
])


// Exercício 2

// Criar uma data da semana passada - WIP
const dataSemanaPassada = new Date()
dataSemanaPassada.setDate(dataSemanaPassada.getDate() - 7)

// Erros de cada service
db.application_logs.aggregate([
    {
        $match: { level: "ERROR" }
    },
    {
        $group: {
            _id: "$service",
            numRequests: { $count: {} }
        }
    }
])

// Total de cada service
db.application_logs.aggregate([
    {
        $group: {
            _id: "$service",
            numRequests: { $count: {} }
        }
    }
])



// Resolução usando o .countDocuments
db.application_logs.countDocuments({
    timestamp: { $gte: dataSemanaPassada }, level: "ERROR"
}) / db.application_logs.countDocuments() * 100



const errors = db.application_logs.aggregate([
    {
        $match: { level: "ERROR" }
    },
    {
        $group: {
            _id: "$service",
            numRequests: { $count: {} }
        }
    }
]).toArray()

const totals = db.application_logs.aggregate([
    {
        $group: {
            _id: "$service",
            numRequests: { $count: {} }
        }
    }
]).toArray()

