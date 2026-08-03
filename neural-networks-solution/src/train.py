import preprocessing
from sklearn.preprocessing import MinMaxScaler
from sklearn.neural_network import MLPClassifier
import joblib

try:
    data = preprocessing.load_data()
    x, y = preprocessing.split_data(data)
    xtrain, xtest, ytrain, ytest =  preprocessing.split_train_test(x, y)
    
    scaler = MinMaxScaler()
    scaler.fit(xtrain)
    xtrain_scaled = scaler.transform(xtrain)
    xtest_scaled = scaler.transform(xtest)
    
    MLP = MLPClassifier(hidden_layer_sizes=(3), batch_size=50, max_iter=200, random_state=123, activation='tanh')
    MLP.fit(xtrain_scaled,ytrain)
    ypred_train = MLP.predict(xtrain_scaled)
    ypred = MLP.predict(xtest_scaled)
    
    joblib.dump(MLP, "models/model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")
    print(x.columns)
    
except Exception as e:
    print("Training failed")