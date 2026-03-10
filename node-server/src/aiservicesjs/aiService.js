import axios from "axios"
import redisClient from "../config/redis.js"
// import { cache } from "react"

export const analyzeMessage = async (message) => {

    // console.log("Mock AI analyzing:", message)

    // return {
    //     verdict: "Unknown",
    //     confidence: 0.5,
    //     explanation: "AI service not connected yet"
    // }

    const cacheKey=message.toLowerCase()

    const cached=await redisClient.get(cacheKey)

    if(cached){
        console.log("Cache hit")

        return JSON.parse(cached)
    }

    console.log("Cache miss -> calling AI service")


    const response=await axios.post(
        "https://ai-service.up.railway.app/analyze",{text:message}
    )

    const result=response.data
    
    await redisClient.set(
        cacheKey,
        JSON.stringify(result),
        {EX: 3600}
    )

    return result 

}
