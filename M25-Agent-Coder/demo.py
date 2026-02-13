"""
M25-Agent-Coder - Code Generation Assistant
"""

def generate_code(prompt):
    """
    Generate code based on user prompt
    """
    print(f"Processing request: {prompt}")
    
    # Generate code based on prompt keywords
    if "spring boot" in prompt.lower() or "rest" in prompt.lower():
        return '''
@RestController
@RequestMapping("/api/tasks")
public class TaskController {
    @Autowired
    private TaskService taskService;
    
    @GetMapping
    public List<Task> getAllTasks() {
        return taskService.findAll();
    }
    
    @PostMapping
    public Task createTask(@RequestBody Task task) {
        return taskService.save(task);
    }
    
    @GetMapping("/{id}")
    public Task getTaskById(@PathVariable Long id) {
        return taskService.findById(id)
            .orElseThrow(() -> new ResourceNotFoundException("Task not found with id: " + id));
    }
    
    @PutMapping("/{id}")
    public Task updateTask(@PathVariable Long id, @RequestBody Task task) {
        Task existingTask = taskService.findById(id)
            .orElseThrow(() -> new ResourceNotFoundException("Task not found with id: " + id));
        
        existingTask.setTitle(task.getTitle());
        existingTask.setDescription(task.getDescription());
        existingTask.setCompleted(task.isCompleted());
        
        return taskService.save(existingTask);
    }
    
    @DeleteMapping("/{id}")
    public ResponseEntity<?> deleteTask(@PathVariable Long id) {
        taskService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}
'''
    elif "websocket" in prompt.lower():
        return '''
@ServerEndpoint("/ws/tasks")
public class TaskWebSocket {
    private static Set<Session> sessions = Collections.synchronizedSet(new HashSet<>());
    
    @OnOpen
    public void onOpen(Session session) {
        System.out.println("Connection established: " + session.getId());
        sessions.add(session);
    }
    
    @OnMessage
    public void onMessage(String message, Session session) {
        System.out.println("Received message: " + message);
        // Broadcast message to all connected clients
        for (Session s : sessions) {
            if (s.isOpen()) {
                try {
                    s.getBasicRemote().sendText("Server received: " + message);
                } catch (IOException e) {
                    e.printStackTrace();
                }
            }
        }
    }
    
    @OnClose
    public void onClose(Session session) {
        System.out.println("Connection closed: " + session.getId());
        sessions.remove(session);
    }
    
    @OnError
    public void onError(Session session, Throwable error) {
        System.err.println("Error occurred: " + error.getMessage());
        error.printStackTrace();
    }
}
'''
    elif "python" in prompt.lower() or "flask" in prompt.lower():
        return '''
from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample task data
tasks = [
    {"id": 1, "title": "Learn Flask", "description": "Master Flask basics", "completed": False},
    {"id": 2, "title": "Build API", "description": "Create RESTful API", "completed": False}
]

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task:
        return jsonify(task)
    return jsonify({"error": "Task not found"}), 404

@app.route('/api/tasks', methods=['POST'])
def create_task():
    new_task = request.get_json()
    new_task['id'] = len(tasks) + 1
    tasks.append(new_task)
    return jsonify(new_task), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task:
        updated_data = request.get_json()
        task.update(updated_data)
        return jsonify(task)
    return jsonify({"error": "Task not found"}), 404

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({"message": "Task deleted"})

if __name__ == '__main__':
    app.run(debug=True)
'''
    elif "docker" in prompt.lower():
        return '''
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
'''
    elif "probability" in prompt.lower() or "predict" in prompt.lower() or "概率" in prompt or "预测" in prompt:
        return '''
import numpy as np
from collections import defaultdict, Counter

class TextProbabilityModel:
    def __init__(self, max_order=10):
        self.max_order = max_order
        self.transitions = defaultdict(Counter)
        self.vocab = set()
    
    def train(self, text):
        self.vocab.update(text)
        for order in range(1, self.max_order + 1):
            for i in range(len(text) - order):
                context = text[i:i+order]
                next_char = text[i+order]
                self.transitions[context][next_char] += 1
    
    def get_probability(self, context, char):
        if context not in self.transitions:
            return 1.0 / len(self.vocab) if self.vocab else 0.0
        total = sum(self.transitions[context].values())
        if total == 0:
            return 1.0 / len(self.vocab) if self.vocab else 0.0
        return self.transitions[context].get(char, 0) / total
    
    def predict_next(self, context):
        for order in range(min(len(context), self.max_order), 0, -1):
            current_context = context[-order:]
            if current_context in self.transitions:
                return max(self.transitions[current_context], 
                          key=self.transitions[current_context].get)
        return np.random.choice(list(self.vocab)) if self.vocab else ''
    
    def calculate_sequence_probability(self, sequence):
        prob = 1.0
        for i in range(1, len(sequence)):
            max_context_len = min(i, self.max_order)
            context = sequence[i - max_context_len:i]
            char = sequence[i]
            char_prob = self.get_probability(context, char)
            prob *= char_prob
        return prob
    
    def correct_prediction(self, text, target):
        corrections = []
        for i in range(len(text)):
            if i >= len(target):
                break
            if text[i] != target[i]:
                corrections.append(i)
                context = text[max(0, i-10):i] if i > 0 else ''
                print(f"Error at {i}: predicted '{text[i]}', correct '{target[i]}'")
        return corrections

def main():
    sample_text = "This is a sample text for training the text probability model."
    model = TextProbabilityModel(max_order=3)
    model.train(sample_text)
    
    # Test probability calculation
    test_context = "sample"
    test_char = " "
    prob = model.get_probability(test_context, test_char)
    print(f"Probability of '{test_char}' given '{test_context}': {prob:.6f}")
    
    # Test prediction
    test_context = "This is a"
    predicted = model.predict_next(test_context)
    print(f"Predicted next char for '{test_context}': '{predicted}'")
    
    # Test sequence probability
    test_sequence = "This is a sample"
    seq_prob = model.calculate_sequence_probability(test_sequence)
    print(f"Sequence probability: {seq_prob:.6f}")

if __name__ == "__main__":
    main()
'''
    else:
        return '''
# Generic code template
# Requirement: ''' + prompt + '''

# Implementation steps:
# 1. Analyze requirements
# 2. Design data structures
# 3. Implement core functionality
# 4. Add test cases
# 5. Optimize performance

def main():
    print("Code generated successfully!")
    print("Requirement: ''' + prompt + '''")

if __name__ == "__main__":
    main()
'''

def main():
    print("=" * 60)
    print("M25-Agent-Coder - Code Generation Assistant")
    print("=" * 60)
    print("Enter your code requirement or 'exit' to quit")
    print("=" * 60)
    
    while True:
        user_input = input("\nRequirement: ")
        
        if user_input.lower() == 'exit':
            print("Thank you, goodbye!")
            break
        
        if not user_input.strip():
            print("Please enter a valid requirement")
            continue
        
        try:
            print("\n" + "-" * 60)
            print("Generating...")
            print("-" * 60)
            
            code = generate_code(user_input)
            
            print("\nGenerated code:")
            print("=" * 60)
            print(code)
            print("=" * 60)
            
            # Ask to save code
            save_option = input("\nSave code to file? (y/n): ")
            if save_option.lower() == 'y':
                filename = input("Enter filename: ")
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(code)
                print(f"Code saved to: {filename}")
                
        except Exception as e:
            print(f"Error generating code: {str(e)}")

if __name__ == "__main__":
    main()