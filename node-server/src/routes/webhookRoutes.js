import express from "express"
import {receiveMessage} from "../controllers/messageController.js"
const router=express.Router()

router.post("/message",receiveMessage)

export default router