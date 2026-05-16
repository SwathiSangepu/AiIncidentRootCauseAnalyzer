package com.example.demo.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

import com.example.demo.service.AIService;

@Controller
public class AIController {
	 private final AIService aiService;

	    public AIController(AIService aiService) {
	        this.aiService = aiService;
	    }

	    @GetMapping("/test")
	    public String test() {
	        return aiService.test();
	
	    }
}
