#!/usr/bin/env python
# coding: utf-8

# In[1]:


from pymongo import MongoClient


# In[2]:


conn = MongoClient ()


# In[3]:


try: 
    conn = MongoClient() 
    print("Connected successfully!!!") 
except:   
    print("Could not connect to MongoDB")


# In[4]:


db = conn.pratica


# In[5]:


colecao = db.cliente


# In[6]:


cursor = colecao.find() 
for record in cursor: 
    print(record) 


# In[ ]:


#colecao = db.cliente
  
inserir_1 = {"CPF":"123.456.789-01","nome":"Antonio Carlos","email":"antoniocarlos@gmail.com"} 
inserir_2 = {"CPF":"987.654.321-02","nome":"Rodrigo Fonseca","email":"rodfonseca@gmail.com"}
  
# Insert Data 
gravado_1 = colecao.insert_one(inserir_1) 
gravado_2 = colecao.insert_one(inserir_2) 
  
print("Data inserted with record ids",gravado_1," ",gravado_2)


# In[ ]:


update_1 = colecao.update_one({"nome":"Antonio Carlos"},{ 
                "$set":{ 
                        "nome":"Antonio Claudio"
                        } 
                  
                })
print("Data inserted with record ids",update_1)


# In[ ]:


delete_1 = colecao.delete_one({"nome":"Antonio Carlos"})
print("Data deleted with record ids",delete_1)


# In[ ]:


delete_2 = colecao.delete_one({"nome":"Rodrigo Fonseca"})
print("Data deleted with record ids",delete_1)


# In[ ]:




