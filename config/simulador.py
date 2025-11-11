import paho.mqtt.client as mqtt
import time
import random

#configuraçoes
broker = "broker.hibemq.com"
port = 1883
topico_temp = "estufa/temperatura"
topico_unid = "estufa/umidade"

class simuladorestufa:
    def __init__(self):
        self.temperatura = 25.0
        self.umidade = 70.0
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.client.on_connect = self.on_connect
    def on_connect(self,client,userdata,flags, rc): #rc
        if rc == 0:
            print(f"conectado ao broker mqtt")
        else:
            print(f"erro ao conectar:{rc}")

    def conectar(self):
        self.client.connect(broker,port, 60)
        self.client.loop_start()
    def simular_dados(self):
        self.temperatura += random.uniform (-0.5,0.5)
        self.umidade += random.uniform(-2,2)

        self.temperatura = max (15, min(35,self.temperatura))
        self.umidade = max(30, min(95, self.umidade))

    def publicar(self):
        self.publicar_dados()

        self.client.publish(topico_temp, f"{self.temperatura:2f}")
        print(f"temperatura:{self.temperatura :.2f}ºc")

        self.client.publish(topico_unid, f"{self.umidade:.2f}%")
        print(f"unidade:{self.umidade:2f}")

    def executar(self):
        """executanto o sumilador"""
        self.conectar()
        print("simulador de estufa iniciado") 
        print(f"broker:{broker}: {port}\n")
        print(f"topicos: {topico_temp}, {topico_unid}\n")

        try:
            while True:
                self.publicar()
                time.sleep(5)
        except KeyboardInterrupt:
            print("\n\n simulador parado")
            self.client.loop_stop()
            self.client.disconnect()

if __name__ == "__main__":
    sim = simuladorestufa()
    sim.executar()
    

              



        