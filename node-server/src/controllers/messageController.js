// import { analyzeMessage } from "../services/aiService.js"
// import twilio from "twilio"

// export const receiveMessage = async (req, res) => {
//     console.log("Request body:", req.body)
//     try {
//         const messageText = req.body.Body
//         console.log("Incoming message:", messageText)
//         const result = await analyzeMessage(messageText)

//         const twiml=new twilio.twiml.MessagingResponse()

//         twiml.message(`Analysis: ${result.verdict}`)

//         // res.json({
//         //     status: "processed",
//         //     analysis: result
//         // })

//         res.type("text/ml")
//         res.send(twiml.toString())
//     } catch (error) {
//         console.error(error)

//         res.status(500).json({
//             error: "Internal Server error"
//         })
//     }
// }
import twilio from "twilio"
import { analyzeMessage } from "../aiservicesjs/aiService.js"

export const receiveMessage = async (req, res) => {

    try {

        const messageText = req.body.Body

        console.log("Incoming message:", messageText)

        const result = await analyzeMessage(messageText)

        const MessagingResponse = twilio.twiml.MessagingResponse
        const twiml = new MessagingResponse()

        twiml.message(`Analysis: ${result.verdict}\n Confidence: ${result.confidence}\n Closest Claim: ${result.closest_claim}`)

        res.writeHead(200, { "Content-Type": "text/xml" })
        res.end(twiml.toString())

    } catch (error) {

        console.error(error)

        res.status(500).send("Server error")

    }

}