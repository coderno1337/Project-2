document.addEventListener('DOMContentLoaded', () => {
    const button = document.getElementById('helloBtn');
    
    button.addEventListener('click', () => {
        alert('Project 2 is up and running!');
        
        // Add a fun little animation effect
        button.style.transform = 'scale(1.1)';
        setTimeout(() => {
            button.style.transform = 'scale(1)';
        }, 200);
    });
});
