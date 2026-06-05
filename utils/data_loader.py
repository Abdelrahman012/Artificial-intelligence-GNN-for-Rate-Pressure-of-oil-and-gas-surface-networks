# Import Libraries
import pandas as pd


class Load_data:
    def load_data(self):
        production = pd.read_csv("Data/preprocessed_data/production_summary.csv")
        production["Date"] = pd.to_datetime(production["Date"])
        ########################################################################################
        all_net_data = pd.read_csv("Data/preprocessed_data/web_data.csv")
        # cahange data type
        obj_pipe_data_cols = all_net_data.select_dtypes(include="object").columns
        for col in obj_pipe_data_cols:
            all_net_data[col] = all_net_data[col].astype("string")
        ###########################
        return production, all_net_data


