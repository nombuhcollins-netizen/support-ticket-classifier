 

 API_URL = "https://sup-ticket-classifier-962d9.containers.snapdeploy.app/predict";

    const explanations ={
      "account": "It looks like an account issue. Try resting your password or logout, then relogin again with your acount details, reset your password and check your email. ",
      "general": "Please don't panick our support team will review and get back to you immediately.",
      "order": "It looks like an order issue. Our support team will look into your problem and get back to you in a shortly.",
      "payment": "This looks like a payment issue. It mentions payment, invoice or charge. What to do: check your last invoice and transaction history.",
      "technical": "It looks like you have encounter a technical issue. Try these quick fix tricks: close the app and reopen, clear cache memory, try restarting the app."
    };


    submitbtn.addEventListener('click', async (e) =>{
      e.preventDefault();
      const text= document.getElementById('text').value;
      const box = document.querySelector('.p1');
      const messageEl = document.getElementById('message');
      const explanationEl = document.getElementById('explanation');

      // Hidding box + clearing old messages every type

      box.style.display = "none";
      messageEl.innerText = "";
      explanationEl.innerText = "";


        // block empty messages

      messageEl.innerText ="";
      explanationEl.innerText ="";
      messageEl.style.color = "black";

      if (!text.trim()){
        messageEl.innerText = "Please type a message before submitting.";
        messageEl.style.color = "red";
        box.style.display ="block"
        return;
           
      }

      try{
         const response = await fetch(API_URL, {method : 'POST',
            headers: {
               'content-Type': 'application/json'
            },
            body: JSON.stringify({message: text})
         });

         if (!response.ok){
            throw new Error(`HTTP Error: ${response.status}`);
         }

         const data = await response.json();
         const category = data.category;
         const explanationText = explanations[category] || "We received your request.";
         console.log(data);

        messageEl.innerText = "Category:" + category; 
        box.style.display = "block";
        explanationEl.innerText = explanationText;
        box.style.display = "block"


      } catch  (error){
        messageEl.innerText = "Something went wrong.Please check if the server is running."
        messageEl.style.color = "red";
        box.style.dispay = "bolck";
        console.error("API Failed:", error);
        
    
      }
    });