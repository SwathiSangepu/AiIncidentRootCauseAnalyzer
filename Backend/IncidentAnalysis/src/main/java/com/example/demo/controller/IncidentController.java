package com.example.demo.controller;

import java.util.Map;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.reactive.function.client.WebClient;

@RestController
@RequestMapping("/api/incidents")
@CrossOrigin("*")
public class IncidentController {


	    private final WebClient webClient =
	            WebClient.create("http://localhost:8000");

	    @GetMapping("/health")
	    public String health() {

	        return "Incident Backend Running";
	    }

	    @PostMapping("/analyze")
	    public Object analyze(@RequestBody Map<String, Object> request) {

	        return webClient.post()
	                .uri("/analyze")
	                .bodyValue(request)
	                .retrieve()
	                .bodyToMono(Object.class)
	                .block();
	    }
	    
	    @PostMapping("/analyze/{id}")
	    public Object analyze(@PathVariable int id) {

	        return webClient.post()
	                .uri("/analyze/" + id)
	                .retrieve()
	                .bodyToMono(Object.class)
	                .block();
	    }
}
