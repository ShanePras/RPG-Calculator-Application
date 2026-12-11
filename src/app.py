import customtkinter as ctk
import battle_utils as bu
from tkinter import filedialog
from tkinter import simpledialog
from tkinter import messagebox
import csv
import math
import random
import sys
import os
import copy
from pathlib import Path

import traceback

def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

ico_path = resource_path("SunSymbol.ico")

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("dark-blue")

b_settings = bu.BattleSettings()    

class OptionWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("RPG Calculator Settings")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.grid_rowconfigure(0, weight=20)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.after(100, self.focus)

        self.entries = []
        self.labels = []

        self.scroll_frame_1 = ctk.CTkScrollableFrame(master=self)
        self.scroll_frame_1.grid(row=0, column=0, columnspan=3, padx=20, pady=20, sticky="nsew")

        self.conf_change_btn = ctk.CTkButton(master=self, corner_radius=5, text="Confirm Changes", command=lambda: conf_changes())
        self.conf_change_btn.grid(row=1, column=0, padx=20, pady=20, sticky="s")

        self.save_btn = ctk.CTkButton(master=self, corner_radius=5, text="Save Settings", command=lambda: save_changes())
        self.save_btn.grid(row=1, column=1, padx=20, pady=20, sticky="s")

        self.load_btn = ctk.CTkButton(master=self, corner_radius=5, text="Load Settings", command=lambda: load_changes())
        self.load_btn.grid(row=1, column=2, padx=20, pady=20, sticky="s")

        #This is all wrapped in a function for ease of view in IDE. It should always be called in the option window.
        def create_menu():
            self.l_atk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Light Attack Multiplier:")
            self.l_atk_label.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Light Attack Multiplier")
            self.l_atk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getLAtkMtp()))
            self.l_atk_entry.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.l_atk_entry)

            self.m_atk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Medium Attack Multiplier:")
            self.m_atk_label.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Medium Attack Multiplier")
            self.m_atk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMAtkMtp()))
            self.m_atk_entry.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.m_atk_entry)

            self.h_atk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Heavy Attack Multiplier:")
            self.h_atk_label.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Heavy Attack Multiplier")
            self.h_atk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getHAtkMtp()))
            self.h_atk_entry.grid(row=2, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.h_atk_entry)

            self.s_atk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Severe Attack Multiplier:")
            self.s_atk_label.grid(row=3, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Severe Attack Multiplier")
            self.s_atk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getSAtkMtp()))
            self.s_atk_entry.grid(row=3, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.s_atk_entry)

            self.c_atk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Colossal Attack Multiplier:")
            self.c_atk_label.grid(row=4, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Colossal Attack Multiplier")
            self.c_atk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getCAtkMtp()))
            self.c_atk_entry.grid(row=4, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.c_atk_entry)

            self.res_wk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Weakness Hit Multiplier:")
            self.res_wk_label.grid(row=5, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Weakness Hit Multiplier")
            self.res_wk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getWeakMtp()))
            self.res_wk_entry.grid(row=5, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.res_wk_entry)

            self.res_re_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Resistance Hit Multiplier:")
            self.res_re_label.grid(row=6, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Resistance Hit Multiplier")
            self.res_re_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getResMtp()))
            self.res_re_entry.grid(row=6, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.res_re_entry)

            self.bf_1_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level 1 Multiplier:")
            self.bf_1_label.grid(row=7, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level 1 Multiplier")
            self.bf_1_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuff1Mtp()))
            self.bf_1_entry.grid(row=7, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.bf_1_entry)

            self.bf_2_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level 2 Multiplier:")
            self.bf_2_label.grid(row=8, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level 2 Multiplier")
            self.bf_2_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuff2Mtp()))
            self.bf_2_entry.grid(row=8, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.bf_2_entry)

            self.bf_3_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level 3 Multiplier:")
            self.bf_3_label.grid(row=9, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level 3 Multiplier")
            self.bf_3_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuff3Mtp()))
            self.bf_3_entry.grid(row=9, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.bf_3_entry)

            self.bf_n1_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level -1 Multiplier:")
            self.bf_n1_label.grid(row=10, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level -1 Multiplier")
            self.bf_n1_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffn1Mtp()))
            self.bf_n1_entry.grid(row=10, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.bf_n1_entry)

            self.bf_n2_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level -2 Multiplier:")
            self.bf_n2_label.grid(row=11, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level -2 Multiplier")
            self.bf_n2_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffn2Mtp()))
            self.bf_n2_entry.grid(row=11, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.bf_n2_entry)

            self.bf_n3_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level -3 Multiplier:")
            self.bf_n3_label.grid(row=12, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level -3 Multiplier")
            self.bf_n3_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffn3Mtp()))
            self.bf_n3_entry.grid(row=12, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.bf_n3_entry)

            self.form_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Backwards Formation Multiplier:")
            self.form_label.grid(row=13, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Backwards Formation Multiplier")
            self.form_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getFormMtp()))
            self.form_entry.grid(row=13, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.form_entry)

            self.charge_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Charge Multiplier:")
            self.charge_label.grid(row=14, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Charge Multiplier")
            self.charge_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getChargeMtp()))
            self.charge_entry.grid(row=14, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.charge_entry)

            self.guard_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Guard Multiplier:")
            self.guard_label.grid(row=15, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Guard Multiplier")
            self.guard_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getGuardMtp()))
            self.guard_entry.grid(row=15, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.guard_entry)

            self.atk_const_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Attack Constant:")
            self.atk_const_label.grid(row=16, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Attack Constant")
            self.atk_const_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAtkConst()))
            self.atk_const_entry.grid(row=16, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.atk_const_entry)

            self.ddg_const_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Dodge Constant:")
            self.ddg_const_label.grid(row=17, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Dodge Constant")
            self.ddg_const_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getDdgConst()))
            self.ddg_const_entry.grid(row=17, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.ddg_const_entry)

            self.crt_const_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Crit Chance Constant:")
            self.crt_const_label.grid(row=18, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Crit Chance Constant")
            self.crt_const_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getCrtConst()))
            self.crt_const_entry.grid(row=18, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.crt_const_entry)

            self.heal_l_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Light Heal Multiplier:")
            self.heal_l_label.grid(row=19, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Light Heal Multiplier")
            self.heal_l_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getLHealMtp()))
            self.heal_l_entry.grid(row=19, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.heal_l_entry)

            self.heal_m_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Medium Heal Multiplier:")
            self.heal_m_label.grid(row=20, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Medium Heal Multiplier")
            self.heal_m_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMHealMtp()))
            self.heal_m_entry.grid(row=20, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.heal_m_entry)

            self.heal_h_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Heavy Heal Multiplier:")
            self.heal_h_label.grid(row=21, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Heavy Heal Multiplier")
            self.heal_h_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getHHealMtp()))
            self.heal_h_entry.grid(row=21, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.heal_h_entry)

            self.burn_dmg_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Burn Damage Multiplier:")
            self.burn_dmg_label.grid(row=22, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Burn Damage Multiplier")
            self.burn_dmg_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBurnDmgMtp()))
            self.burn_dmg_entry.grid(row=22, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.burn_dmg_entry)

            self.frost_crt_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Frostbite Crit Multiplier:")
            self.frost_crt_label.grid(row=23, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Frostbite Crit Multiplier")
            self.frost_crt_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getFrostbiteCritMtp()))
            self.frost_crt_entry.grid(row=23, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.frost_crt_entry)

            self.shock_dmg_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Shock Damage Multiplier:")
            self.shock_dmg_label.grid(row=24, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Shock Damage Multiplier")
            self.shock_dmg_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getShockDmgMtp()))
            self.shock_dmg_entry.grid(row=24, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.shock_dmg_entry)

            self.heavy_def_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Heavy Defense Multiplier:")
            self.heavy_def_label.grid(row=25, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Heavy Defense Multiplier")
            self.heavy_def_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getHeavyDefMtp()))
            self.heavy_def_entry.grid(row=25, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.heavy_def_entry)

            self.daze_ddg_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Daze Dodge Multiplier:")
            self.daze_ddg_label.grid(row=26, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Daze Dodge Multiplier")
            self.daze_ddg_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getDazeDdgMtp()))
            self.daze_ddg_entry.grid(row=26, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.daze_ddg_entry)

            self.rage_atk_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Rage Attack Multiplier:")
            self.rage_atk_label.grid(row=27, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Rage Attack Multiplier")
            self.rage_atk_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getRageAtkMtp()))
            self.rage_atk_entry.grid(row=27, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.rage_atk_entry)

            self.rage_def_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Rage Defense Multiplier:")
            self.rage_def_label.grid(row=28, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Rage Defense Multiplier")
            self.rage_def_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getRageDefMtp()))
            self.rage_def_entry.grid(row=28, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.rage_def_entry)

            self.fear_agi_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Fear Agility Multiplier:")
            self.fear_agi_label.grid(row=29, column=0, padx=10, pady=10, sticky="nsew")
            self.labels.append("Fear Agility Multiplier")
            self.fear_agi_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getFearAgiMtp()))
            self.fear_agi_entry.grid(row=29, column=1, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.fear_agi_entry)

            self.l_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Light Attack MP:")
            self.l_atk_mp_label.grid(row=0, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Light Attack MP")
            self.l_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getLAtkMp()))
            self.l_atk_mp_entry.grid(row=0, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.l_atk_mp_entry)

            self.m_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Medium Attack MP:")
            self.m_atk_mp_label.grid(row=1, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Medium Attack MP")
            self.m_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMAtkMp()))
            self.m_atk_mp_entry.grid(row=1, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.m_atk_mp_entry)

            self.h_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Heavy Attack MP:")
            self.h_atk_mp_label.grid(row=2, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Heavy Attack MP")
            self.h_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getHAtkMp()))
            self.h_atk_mp_entry.grid(row=2, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.h_atk_mp_entry)

            self.s_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Severe Attack MP:")
            self.s_atk_mp_label.grid(row=3, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Severe Attack MP")
            self.s_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getSAtkMp()))
            self.s_atk_mp_entry.grid(row=3, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.s_atk_mp_entry)

            self.c_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Colossal Attack MP:")
            self.c_atk_mp_label.grid(row=4, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Colossal Attack MP")
            self.c_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getCAtkMp()))
            self.c_atk_mp_entry.grid(row=4, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.c_atk_mp_entry)

            self.atk_all_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Attack All MP Increase:")
            self.atk_all_mp_label.grid(row=5, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Attack All MP Increase")
            self.atk_all_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAtkAllMpAdd()))
            self.atk_all_mp_entry.grid(row=5, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.atk_all_mp_entry)

            self.multi_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Multi Attack MP Increase:")
            self.multi_atk_mp_label.grid(row=6, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Multi Attack MP Increase")
            self.multi_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMultiattackMpAdd()))
            self.multi_atk_mp_entry.grid(row=6, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.multi_atk_mp_entry)

            self.multi_drnspl_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Drain/Splash Attack MP Increase:")
            self.multi_drnspl_mp_label.grid(row=7, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Drain/Splash Attack MP Increase")
            self.multi_drnspl_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getDrnSplAtkMpAdd()))
            self.multi_drnspl_mp_entry.grid(row=7, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.multi_drnspl_mp_entry)

            self.row_atk_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Row Attack MP Increase:")
            self.row_atk_mp_label.grid(row=8, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Row Attack MP Increase")
            self.row_atk_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getRowAtkMpAdd()))
            self.row_atk_mp_entry.grid(row=8, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.row_atk_mp_entry)

            self.nor_mp_gain_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Normal MP Gain Percentage:")
            self.nor_mp_gain_label.grid(row=9, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Normal MP Gain Percentage")
            self.nor_mp_gain_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getNorMPGain()))
            self.nor_mp_gain_entry.grid(row=9, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.nor_mp_gain_entry)

            self.res_mp_gain_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Resist MP Gain Percentage:")
            self.res_mp_gain_label.grid(row=10, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Resist MP Gain Percentage")
            self.res_mp_gain_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getResMPGain()))
            self.res_mp_gain_entry.grid(row=10, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.res_mp_gain_entry)

            self.wk_mp_gain_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Weak MP Gain Percentage:")
            self.wk_mp_gain_label.grid(row=11, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Weak MP Gain Percentage")
            self.wk_mp_gain_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getWeakMPGain()))
            self.wk_mp_gain_entry.grid(row=11, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.wk_mp_gain_entry)

            self.nu_mp_gain_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Null MP Gain Percentage:")
            self.nu_mp_gain_label.grid(row=12, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Null MP Gain Percentage")
            self.nu_mp_gain_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getNullMPGain()))
            self.nu_mp_gain_entry.grid(row=12, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.nu_mp_gain_entry)

            self.ddg_mp_gain_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Dodge MP Gain Percentage:")
            self.ddg_mp_gain_label.grid(row=13, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Dodge MP Gain Percentage")
            self.ddg_mp_gain_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getDodgeMPGain()))
            self.ddg_mp_gain_entry.grid(row=13, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.ddg_mp_gain_entry)

            self.l_hl_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Light Heal MP:")
            self.l_hl_mp_label.grid(row=14, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Light Heal MP")
            self.l_hl_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getLHealMp()))
            self.l_hl_mp_entry.grid(row=14, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.l_hl_mp_entry)

            self.m_hl_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Medium Heal MP:")
            self.m_hl_mp_label.grid(row=15, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Medium Heal MP")
            self.m_hl_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMHealMp()))
            self.m_hl_mp_entry.grid(row=15, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.m_hl_mp_entry)

            self.h_hl_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Heavy Heal MP:")
            self.h_hl_mp_label.grid(row=16, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Heavy Heal MP")
            self.h_hl_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getHHealMp()))
            self.h_hl_mp_entry.grid(row=16, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.h_hl_mp_entry)

            self.hl_all_mp_gain_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Heal All MP Increase:")
            self.hl_all_mp_gain_label.grid(row=17, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Heal All MP Increase")
            self.hl_all_mp_gain_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getHealAllMpAdd()))
            self.hl_all_mp_gain_entry.grid(row=17, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.hl_all_mp_gain_entry)

            self.guard_mp_perc_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Guard MP Percentage:")
            self.guard_mp_perc_label.grid(row=18, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Guard MP Percentage")
            self.guard_mp_perc_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getGuardMp()))
            self.guard_mp_perc_entry.grid(row=18, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.guard_mp_perc_entry)

            self.charge_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Charge MP Cost:")
            self.charge_mp_label.grid(row=19, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Charge MP Cost")
            self.charge_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getChargeMp()))
            self.charge_mp_entry.grid(row=19, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.charge_mp_entry)

            self.scan_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Scan MP Cost:")
            self.scan_mp_label.grid(row=20, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Scan MP Cost")
            self.scan_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getScanMp()))
            self.scan_mp_entry.grid(row=20, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.scan_mp_entry)

            self.buff_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff MP Cost:")
            self.buff_mp_label.grid(row=21, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff MP Cost")
            self.buff_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffMp()))
            self.buff_mp_entry.grid(row=21, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.buff_mp_entry)

            self.buff_all_mp_add_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff All MP Increase:")
            self.buff_all_mp_add_label.grid(row=22, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff All MP Increase")
            self.buff_all_mp_add_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffAllMpAdd()))
            self.buff_all_mp_add_entry.grid(row=22, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.buff_all_mp_add_entry)

            self.buff_lvl_mp_add_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Level MP Increase:")
            self.buff_lvl_mp_add_label.grid(row=23, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Level MP Increase")
            self.buff_lvl_mp_add_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffLvlMpAdd()))
            self.buff_lvl_mp_add_entry.grid(row=23, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.buff_lvl_mp_add_entry)

            self.buff_extra_stat_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Buff Extra Stat MP Increase:")
            self.buff_extra_stat_mp_label.grid(row=24, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Buff Extra Stat MP Increase")
            self.buff_extra_stat_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getBuffExtraStatMpAdd()))
            self.buff_extra_stat_mp_entry.grid(row=24, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.buff_extra_stat_mp_entry)

            self.ail_one_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Ailment One MP Cost:")
            self.ail_one_mp_label.grid(row=25, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Ailment One MP Cost")
            self.ail_one_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAilmentOneMp()))
            self.ail_one_mp_entry.grid(row=25, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.ail_one_mp_entry)

            self.ail_all_mp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Ailment All MP Cost:")
            self.ail_all_mp_label.grid(row=26, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Ailment All MP Cost")
            self.ail_all_mp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAilmentAllMp()))
            self.ail_all_mp_entry.grid(row=26, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.ail_all_mp_entry)

            self.ail_mp_one_add_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Ailment MP One Increase:")
            self.ail_mp_one_add_label.grid(row=27, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Ailment MP One Increase")
            self.ail_mp_one_add_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAilmentMpAddOne()))
            self.ail_mp_one_add_entry.grid(row=27, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.ail_mp_one_add_entry)

            self.ail_mp_all_add_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Ailment MP All Increase:")
            self.ail_mp_all_add_label.grid(row=28, column=2, padx=10, pady=10, sticky="nsew")
            self.labels.append("Ailment MP All Increase")
            self.ail_mp_all_add_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAilmentMpAddAll()))
            self.ail_mp_all_add_entry.grid(row=28, column=3, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.ail_mp_all_add_entry)

            self.max_undo_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Max Amount of Undos:")
            self.max_undo_label.grid(row=0, column=4, padx=10, pady=10, sticky="nsew")
            self.labels.append("Max Amount of Undos")
            self.max_undo_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMaxUndos()))
            self.max_undo_entry.grid(row=0, column=5, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.max_undo_entry)

            self.multi_degrade_mtp_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Multihit Degrade Multiplier:")
            self.multi_degrade_mtp_label.grid(row=1, column=4, padx=10, pady=10, sticky="nsew")
            self.labels.append("Multihit Degrade Multiplier")
            self.multi_degrade_mtp_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getMultiHitDegradeMtp()))
            self.multi_degrade_mtp_entry.grid(row=1, column=5, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.multi_degrade_mtp_entry)

            self.attack_variance_label = ctk.CTkLabel(master=self.scroll_frame_1, text="Attack Variance Percent:")
            self.attack_variance_label.grid(row=2, column=4, padx=10, pady=10, sticky="nsew")
            self.labels.append("Attack Variance Percent")
            self.attack_variance_entry = ctk.CTkEntry(master=self.scroll_frame_1, placeholder_text=str(b_settings.getAttackVariance()))
            self.attack_variance_entry.grid(row=2, column=5, padx=10, pady=10, sticky="nsew")
            self.entries.append(self.attack_variance_entry)

        def conf_changes(): 
            any_value_updated = False
            try:               
                for i in range(len(self.entries)):
                    if self.entries[i].get() != "":
                        any_value_updated = True
                        b_settings.set_lst[i] = float(self.entries[i].get())
                if any_value_updated:
                    messagebox.showinfo("Options Updated", "Values Successfully Updated!")
                    master.guardLabelChange()
                    master.chargeLabelChange()
                    master.scanLabelChange()
            except ValueError:
                messagebox.showerror("Error", "Invalid Type in an Entry. Please Input Only Float Values.")
            finally:
                self.destroy()

        def save_changes():
            check_save = messagebox.askyesno(title="Confirmation", message="Do you want to confirm your settings before saving them?")
            
            try: 
                if check_save:
                    any_value_updated = False
                    for i in range(len(self.entries)):
                        if self.entries[i].get() != "":
                            any_value_updated = True
                            b_settings.set_lst[i] = float(self.entries[i].get())
                    if any_value_updated:
                        messagebox.showinfo("Options Updated", "Values Were Updated Before Saving")
                        master.guardLabelChange()
                        master.chargeLabelChange()
                        master.scanLabelChange()

                dir_path = filedialog.askdirectory(title="Select Folder to Save To")

                if dir_path:
                    file_name = simpledialog.askstring("Input", "Type Name of Save (Without Extensions)")
                    if file_name:
                        file_name += ".csv"

                        data = []
                        for i in range(len(self.entries)):
                            if self.entries[i].get():
                                entry = float(self.entries[i].get())
                            else:
                                entry = float(self.entries[i].cget("placeholder_text"))

                            data.append((self.labels[i], entry))

                        file_path = Path(dir_path) / file_name

                        with open(file_path, mode="w", newline="", encoding="utf=8") as f:
                            writer = csv.writer(f)
                            writer.writerows(data)
                            messagebox.showinfo("Success", "File successfully saved.")
                            f.close()
                    else:
                        messagebox.showerror('Error', "No save name given.")
                        return
            except ValueError:
                print(len(self.entries[0].get()))
                messagebox.showerror("Error", "Invalid Type in an Entry. Please Input Only Float Values.")

        def load_changes():
            file_path = filedialog.askopenfilename(
                title="Import CSV",
                filetypes=[("CSV files", "*.csv")]
            )

            #Temporary save in case things go wrong
            temp_save = []
            for i in range(len(self.entries)):
                if self.entries[i].get():
                    temp_save.append(self.entries[i].get())
                else:
                    temp_save.append(self.entries[i].cget("placeholder_text"))

            def temp_save_reload():
                for i in range(len(self.entries)):
                    self.entries[i].set(temp_save[i])

            if file_path:
                try:
                    with open(file_path, "r") as f:
                        data = csv.reader(f)
                        
                        i = 0
                        for row in data:
                            float_check = float(row[1])
                            self.entries[i].set(str(float_check))
                            i += 1

                    if i != len(self.entries):
                        temp_save_reload()
                        messagebox.showerror("Error", "CSV file is missing rows.")
                    else:
                        messagebox.showinfo("Success", "Settings data successfully imported. Make sure to confirm changes.")
                except SyntaxError:
                    temp_save_reload()
                    messagebox.showerror("Error", "Error: CSV File is incorrectly formated.")
                except ValueError:
                    temp_save_reload()
                    messagebox.showerror("Error", "Error: Bad type in CSV file. Settngs files can only use floats.")
                except IndexError:
                    temp_save_reload()
                    messagebox.showerror("Error", "Error: CSV file is missing data.")
                finally:
                    f.close()
            else:
                messagebox.showerror("Error", "No file selected.")

        create_menu()

class BattlerContainer(ctk.CTkFrame):
    class InfoWindow(ctk.CTkToplevel):
        def __init__(self, master, **kwargs):
            super().__init__(master, **kwargs)
            battler = master.battler

            self.title("Battler Stats")
            self.geometry("1280x720")
            self.iconbitmap(ico_path)
    
            self.grid_rowconfigure(0, weight=1)
            self.grid_rowconfigure(1, weight=1)
            self.grid_rowconfigure(2, weight=2)
            self.grid_rowconfigure(3, weight=1)
            self.grid_columnconfigure(0, weight=1)
            self.grid_columnconfigure(1, weight=1)
            self.grid_columnconfigure(2, weight=1)
            self.grid_columnconfigure(3, weight=1)
            self.grid_columnconfigure(4, weight=1)
            self.grid_columnconfigure(5, weight=1)
            self.grid_columnconfigure(6, weight=1)
            self.grid_columnconfigure(7, weight=1)
            self.grid_columnconfigure(8, weight=1)
            self.grid_columnconfigure(9, weight=1)
    
            self.after(100, self.focus)

            def resistToString(resist:int):
                match resist:
                    case 0: return "Normal"
                    case 1: return "Weak"
                    case 2: return "Resist"
                    case 3: return "Null"
                    case 4: return "Reflect"
                    case 5: return "Drain"
                    case _: 
                        print("Error in info window, resist to string.")
                        return "Zero"

            self.name_str = "Name: " + battler.name
            self.name_lbl = ctk.CTkLabel(master=self, text=self.name_str)
            self.name_lbl.grid(row=0, column=3, padx=10, pady=10)

            self.tag_str = "Label: " + battler.label
            self.tag_lbl = ctk.CTkLabel(master=self, text=self.tag_str)
            self.tag_lbl.grid(row=0, column=6, padx=10, pady=10)

            self.stre_str = "Strength: " + str(battler.strength)
            self.stre_lbl = ctk.CTkLabel(master=self, text=self.stre_str)
            self.stre_lbl.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

            self.mag_str = "Magic: " + str(battler.magic)
            self.mag_lbl = ctk.CTkLabel(master=self, text=self.mag_str)
            self.mag_lbl.grid(row=1, column=2, columnspan=2, padx=10, pady=10)

            self.def_str = "Defense: " + str(battler.defense)
            self.def_lbl = ctk.CTkLabel(master=self, text=self.def_str)
            self.def_lbl.grid(row=1, column=4, columnspan=2, padx=10, pady=10)

            self.agi_str = "Agility: " + str(battler.agility)
            self.agi_lbl = ctk.CTkLabel(master=self, text=self.agi_str)
            self.agi_lbl.grid(row=1, column=6, columnspan=2, padx=10, pady=10)

            self.luk_str = "Luck: " + str(battler.luck)
            self.luk_lbl = ctk.CTkLabel(master=self, text=self.luk_str)
            self.luk_lbl.grid(row=1, column=8, columnspan=2, padx=10, pady=10)

            self.sl_res_str = "Slash:\n" + resistToString(battler.slash_resist)
            self.sl_res_lbl = ctk.CTkLabel(master=self, text=self.sl_res_str)
            self.sl_res_lbl.grid(row=2, column=0, padx=10, pady=10)

            self.st_res_str = "Strike:\n" + resistToString(battler.strike_resist)
            self.st_res_lbl = ctk.CTkLabel(master=self, text=self.st_res_str)
            self.st_res_lbl.grid(row=2, column=1, padx=10, pady=10)

            self.pi_res_str = "Pierce:\n" + resistToString(battler.pierce_resist)
            self.pi_res_lbl = ctk.CTkLabel(master=self, text=self.pi_res_str)
            self.pi_res_lbl.grid(row=2, column=2, padx=10, pady=10)

            self.fi_res_str = "Fire:\n" + resistToString(battler.fire_resist)
            self.fi_res_lbl = ctk.CTkLabel(master=self, text=self.fi_res_str)
            self.fi_res_lbl.grid(row=2, column=3, padx=10, pady=10)

            self.wa_res_str = "Water:\n" + resistToString(battler.water_resist)
            self.wa_res_lbl = ctk.CTkLabel(master=self, text=self.wa_res_str)
            self.wa_res_lbl.grid(row=2, column=4, padx=10, pady=10)

            self.li_res_str = "Lightning:\n" + resistToString(battler.lightning_resist)
            self.li_res_lbl = ctk.CTkLabel(master=self, text=self.li_res_str)
            self.li_res_lbl.grid(row=2, column=5, padx=10, pady=10)

            self.ea_res_str = "Earth:\n" + resistToString(battler.earth_resist)
            self.ea_res_lbl = ctk.CTkLabel(master=self, text=self.ea_res_str)
            self.ea_res_lbl.grid(row=2, column=6, padx=10, pady=10)

            self.wi_res_str = "Wind:\n" + resistToString(battler.wind_resist)
            self.wi_res_lbl = ctk.CTkLabel(master=self, text=self.wi_res_str)
            self.wi_res_lbl.grid(row=2, column=7, padx=10, pady=10)

            self.ot_res_str = "Other:\n" + resistToString(battler.other_resist)
            self.ot_res_lbl = ctk.CTkLabel(master=self, text=self.ot_res_str)
            self.ot_res_lbl.grid(row=2, column=8, padx=10, pady=10)

    def __init__(self, master, app, **kwargs):
        super().__init__(master, **kwargs)
        self.app = app

    def assignBattler(self, _battler:bu.Battler):
        #This method should be called immediately after init. It just has a seperate method because constructor parameters cant take both battler and master
        #This is also used to re-render each container when they update
        self.columnconfigure(0, weight=4)
        self.columnconfigure(1, weight=2)
        self.columnconfigure(2, weight=2)
        self.columnconfigure(3, weight=1)
        self.columnconfigure(4, weight=1)
        self.columnconfigure(5, weight=1)

        self.battler = _battler
        self.info_window = None

        def info_callback():
            if self.info_window is None or not self.info_window.winfo_exists():
                self.info_window = BattlerContainer.InfoWindow(master=self)
            else:
                self.info_window.focus()

        self.pack(pady=10, padx=10, fill="both", expand=True)
        
        self.name_lbl = ctk.CTkLabel(master=self, text=self.battler.name)
        self.name_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        hp_string = "HP: " + str(self.battler.hp) + "/" + str(self.battler.max_hp)
        self.hp_label = ctk.CTkLabel(master=self, text=hp_string)
        self.hp_label.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        mp_string = "MP: " + str(self.battler.mp) + "/" + str(self.battler.max_mp)
        self.mp_label = ctk.CTkLabel(master=self, text=mp_string)
        self.mp_label.grid(row=0, column=2, padx=10, pady=10, sticky="nsew")

        atk_lvl_string = "ATK LVL: " + str(self.battler.attack_level)
        self.atk_lvl_label = ctk.CTkLabel(master=self, text=atk_lvl_string)
        self.atk_lvl_label.grid(row=0, column=3, padx=10, pady=10, sticky="nsew")

        def_lvl_string = "DEF LVL: " + str(self.battler.defense_level)
        self.def_lvl_label = ctk.CTkLabel(master=self, text=def_lvl_string)
        self.def_lvl_label.grid(row=0, column=4, padx=10, pady=10, sticky="nsew")

        agi_lvl_string = "AGI LVL: " + str(self.battler.agility_level)
        self.agi_lvl_label = ctk.CTkLabel(master=self, text=agi_lvl_string)
        self.agi_lvl_label.grid(row=0, column=5, padx=10, pady=10, sticky="nsew")

        def form_switch():
            s = ""
            if self.formation_var.get():
                self.formation_switch.configure(text="Position: Front")
                self.battler.formation = True
                s += self.battler.name + " moved to the front."
            else:
                self.formation_switch.configure(text="Position: Back")
                self.battler.formation = False
                s += self.battler.name + " moved to the back."

            self.app.log_console.configure(text=s)
            app.undo_redo_stack.addToUndoList()
        if self.battler.formation == True: 
            self.formation_var = ctk.BooleanVar(value=True)
            self.formation_switch = ctk.CTkSwitch(master=self, text="Position: Front", command=lambda: form_switch(), variable=self.formation_var, onvalue=True, offvalue=False)
        else: 
            self.formation_var = ctk.BooleanVar(value=False)
            self.formation_switch = ctk.CTkSwitch(master=self, text="Position: Back", command=lambda: form_switch(), variable=self.formation_var, onvalue=True, offvalue=False)
        self.formation_switch.grid(row=1, column=1, padx=10, pady=10, sticky="ns")

        def guard_switch():
            s = ""
            if self.guard_var.get():
                mp_add = math.floor(self.battler.max_mp * b_settings.getGuardMp())
                self.battler.mp += mp_add
                if self.battler.mp > self.battler.max_mp:
                    self.battler.mp = self.battler.max_mp
                mp_string = "MP: " + str(self.battler.mp) + "/" + str(self.battler.max_mp)
                self.mp_label.configure(text=mp_string)

                self.guard_switch.configure(text="  Is Guarding  ")
                self.battler.guard = True

                s += self.battler.name + " is guarding."
            else:
                ask = messagebox.askyesno("Warning", "Do you want to return MP?")
                if ask:
                    mp_subtract = math.floor(self.battler.max_mp * b_settings.getGuardMp())
                    self.battler.mp -= mp_subtract
                    if self.battler.mp < 0:
                        self.battler.mp = 0
                mp_string = "MP: " + str(self.battler.mp) + "/" + str(self.battler.max_mp)
                self.mp_label.configure(text=mp_string)

                self.guard_switch.configure(text="Not Guarding")
                self.battler.guard = False

                s += self.battler.name + " is no longer guarding."
            self.app.log_console.configure(text=s)
            self.app.undo_redo_stack.addToUndoList()
        if self.battler.guard == True: 
            self.guard_var = ctk.BooleanVar(value=True)
            self.guard_switch = ctk.CTkSwitch(master=self, text="  Is Guarding  ", command=lambda: guard_switch(), variable=self.guard_var, onvalue=True, offvalue=False)
        else: 
            self.guard_var = ctk.BooleanVar(value=False)
            self.guard_switch = ctk.CTkSwitch(master=self, text="Not Guarding", command=lambda: guard_switch(), variable=self.guard_var, onvalue=True, offvalue=False)
        self.guard_switch.grid(row=1, column=2, padx=10, pady=10, sticky="ns")

        def charge_callback():
            def charge():
                self.battler.mp -= b_settings.getChargeMp()
                if self.battler.mp < 0: self.battler.mp = 0
                mp_string = "MP: " + str(self.battler.mp) + "/" + str(self.battler.max_mp)
                self.mp_label.configure(text=mp_string)

                self.battler.charge = True
                self.charge_btn.configure(text="Charged", command=uncharge_callback)

                s = ""
                s += self.battler.name + " is charged."
                self.app.log_console.configure(text=s)

            if self.battler.mp < b_settings.getChargeMp():
                ask = messagebox.askyesno("Warning", "Warning, MP too low. Do you want to ignore MP cost?")
                if ask: charge()
            else:
                charge()
            app.undo_redo_stack.addToUndoList()

        def uncharge_callback():
            ask = messagebox.askyesno("Warning", "Do you want to return MP?")
            if ask:
                self.battler.mp += b_settings.getChargeMp()
                if self.battler.mp > self.battler.max_mp:
                    self.battler.mp = self.battler.max_mp
            mp_string = "MP: " + str(self.battler.mp) + "/" + str(self.battler.max_mp)
            self.mp_label.configure(text=mp_string)

            self.battler.charge = False
            self.charge_btn.configure(text="Charge", command=charge_callback)

            app.undo_redo_stack.addToUndoList()

            s = ""
            s += self.battler.name + " is no longer charged."
            self.app.log_console.configure(text=s)

        if self.battler.charge:
            self.charge_btn = ctk.CTkButton(master=self, text="Charged", command=uncharge_callback)
        else:
            self.charge_btn = ctk.CTkButton(master=self, text="Charge", command=charge_callback)
        self.charge_btn.grid(row=1, column=3, padx=10, pady=10, sticky="nsew")

        status_string = "Status: " + self.battler.status
        self.status_label = ctk.CTkLabel(master=self, text=status_string)
        self.status_label.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        self.info_button = ctk.CTkButton(master=self, text="Info", command=info_callback)
        self.info_button.grid(row=1, column=5, padx=10, pady=10, sticky="nsew")

class SwapFighterWindow(ctk.CTkToplevel):
    class BattlerInfoContainer(ctk.CTkFrame):
        def __init__(self, master, battler:"bu.Battler", **kwargs):
            super().__init__(master, **kwargs)

            self.grid_rowconfigure(0, weight=1)
            self.grid_columnconfigure(0, weight=3)
            self.grid_columnconfigure(1, weight=1)
            self.grid_columnconfigure(2, weight=1)
            self.grid_columnconfigure(3, weight=1)
            self.grid_columnconfigure(4, weight=1)
            self.grid_columnconfigure(5, weight=1)
            self.grid_columnconfigure(6, weight=1)

            self.name_lbl = ctk.CTkLabel(master=self, text=battler.name)
            self.name_lbl.grid(row=0, column=0, padx=10, pady=10)

            hp_string = "HP: " + str(battler.hp) + "/" + str(battler.max_hp)
            self.hp_lbl = ctk.CTkLabel(master=self, text=hp_string)
            self.hp_lbl.grid(row=0, column=1, padx=10, pady=10)

            mp_string = "MP: " + str(battler.mp) + "/" + str(battler.max_mp)
            self.mp_lbl = ctk.CTkLabel(master=self, text=mp_string)
            self.mp_lbl.grid(row=0, column=2, padx=10, pady=10)

            atk_string = "ATK LVL: " + str(battler.attack_level)
            self.atk_lbl = ctk.CTkLabel(master=self, text=atk_string)
            self.atk_lbl.grid(row=0, column=3, padx=10, pady=10)

            def_string = "DEF LVL: " + str(battler.defense_level)
            self.def_lbl = ctk.CTkLabel(master=self, text=def_string)
            self.def_lbl.grid(row=0, column=4, padx=10, pady=10)

            agi_string = "AGI LVL: " + str(battler.agility_level)
            self.agi_lbl = ctk.CTkLabel(master=self, text=agi_string)
            self.agi_lbl.grid(row=0, column=5, padx=10, pady=10)

            status_string = "Status: " + str(battler.status)
            self.status_lbl = ctk.CTkLabel(master=self, text=status_string)
            self.status_lbl.grid(row=0, column=6, padx=10, pady=10)

    def __init__(self, master, is_a:bool, **kwargs):
        super().__init__(master, **kwargs)

        self.title("RPG Calculator Settings")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=6)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.after(100, self.focus)

        def swap_fighters():
            if self.active_menu.get() == "" or self.inactive_menu.get() == "":
                messagebox.showerror("Error", "Error, please select two fighters to swap.")
                return

            active_tag = self.active_menu.get()
            inactive_tag = self.inactive_menu.get()

            active_name = master.findName(active_tag)
            inactive_name = master.findNameInactive(inactive_tag)
            s = ""
            s += active_name + " swapped out with " + inactive_name + "."
 
            master.swapBattler(active_tag, inactive_tag, is_a)
            master.undo_redo_stack.addToUndoList()
            master.log_console.configure(text=s)
            self.destroy()

        self.active_lbl = ctk.CTkLabel(master=self, text="Active Fighters")
        self.active_lbl.grid(row=0, column=0, padx=10, pady=10)

        self.inactive_lbl = ctk.CTkLabel(master=self, text="Inactive Fighters")
        self.inactive_lbl.grid(row=0, column=1, padx=10, pady=10)

        self.active_frame = ctk.CTkScrollableFrame(master=self, corner_radius=5, border_width=2, border_color="#e6f7ff", fg_color="#3a4b5c")
        self.active_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        self.inactive_frame = ctk.CTkScrollableFrame(master=self, corner_radius=5, border_width=2, border_color="#e6f7ff", fg_color="#3a4b5c")
        self.inactive_frame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

        self.active_menu = ctk.CTkOptionMenu(master=self, values=[])
        self.active_menu.grid(row=2, column=0, padx=10, pady=10)

        self.inactive_menu = ctk.CTkOptionMenu(master=self, values=[])
        self.inactive_menu.grid(row=2, column=1, padx=10, pady=10)

        if is_a:
            active_battlers = master.getBattlersInList(True)
            inactive_battlers = master.a_inactive_battlers

            active_values = master.getBattlerLabelsInList(True)
            inactive_values = master.getBattlerLabelsInInactive(True)
        else:
            active_battlers = master.getBattlersInList(False)
            inactive_battlers = master.b_inactive_battlers

            active_values = master.getBattlerLabelsInList(False)
            inactive_values = master.getBattlerLabelsInInactive(False)

        self.active_menu.configure(values=active_values)
        self.inactive_menu.configure(values=inactive_values)
        self.active_menu.set("")
        self.inactive_menu.set("")

        for battler in active_battlers:
            container = self.BattlerInfoContainer(self.active_frame, battler)
            container.pack(pady=10, padx=10, fill="both", expand=True)

        for battler in inactive_battlers:
            container = self.BattlerInfoContainer(self.inactive_frame, battler)
            container.pack(pady=10, padx=10, fill="both", expand=True)

        self.swap_btn = ctk.CTkButton(master=self, text="Confirm", command=swap_fighters)
        self.swap_btn.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="s")

class AttackWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Attack Menu")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=2)
        self.grid_columnconfigure(2, weight=2)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_columnconfigure(5, weight=2)
        self.grid_columnconfigure(6, weight=2)

        self.after(100, self.focus)

        self.mp_cost = 0

        def type_menu_callback(choice:str):
            match choice:
                case "Attack":
                    self.mp_limit_switch.grid_forget()
                    self.mp_cost_lbl.configure(text="MP Cost: 0")

                    self.defender_lbl.configure(text="Defender:")
                    self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.def_team_sw.grid_forget()
                    self.defender_splash_team_lbl.grid_forget()

                    self.mp_cost = 0

                    self.severity_lbl.grid_forget()
                    self.severity_menu.grid_forget()

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()
                case "Power Attack":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Defender:")
                    self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.def_team_sw.grid_forget()
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()
                case "Attack All":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Defending Team:")
                    self.defender_menu.grid_forget()
                    self.def_team_sw.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()
                case "Multi Attack":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)

                    self.defender_lbl.configure(text="Defender:")
                    self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.def_team_sw.grid_forget()
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid(row=2, column=2, padx=10, pady=10, sticky="e")
                    self.multi_atk_m_button.grid(row=2, column=3, padx=10, pady=10)
                    self.multi_atk_p_button.grid(row=2, column=4, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()
                case "Ailment Attack":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Defender:")
                    self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.def_team_sw.grid_forget()
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid(row=0, column=5, padx=10, pady=10, sticky="e")
                    self.ailment_menu.grid(row=0, column=6, padx=10, pady=10, sticky="w")
                    self.ailment_chance_lbl.grid(row=2, column=2, padx=10, pady=10, sticky="e")
                    self.ailment_chance_menu.grid(row=2, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                case "Ailment Attack All":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Defending Team:")
                    self.defender_menu.grid_forget()
                    self.def_team_sw.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid(row=0, column=5, padx=10, pady=10, sticky="e")
                    self.ailment_menu.grid(row=0, column=6, padx=10, pady=10, sticky="w")
                    self.ailment_chance_lbl.grid(row=2, column=2, padx=10, pady=10, sticky="e")
                    self.ailment_chance_menu.grid(row=2, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                case "Drain Attack":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Defender:")
                    self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.def_team_sw.grid_forget()
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()
                case "Splash Attack":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Primary Defender:")
                    self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.defender_splash_team_lbl.grid(row=0, column=5, padx=10, pady=10, sticky="e")
                    self.def_team_sw.grid(row=0, column=6, padx=10, pady=10, sticky="w")
                    def_team_sw()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid(row=2, column=2, padx=10, pady=10, sticky="e")
                    self.second_element_menu.grid(row=2, column=3, columnspan=2, padx=10, pady=10, sticky="w")

                    self.row_fm_switch.grid_forget()

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()
                case "Row Attack":
                    self.mp_limit_switch.grid(row=2, column=5, columnspan=2, padx=10, pady=10)
                    severity_menu_callback(self.severity_menu_var.get())

                    self.defender_lbl.configure(text="Defending Team:")
                    self.defender_menu.grid_forget()
                    self.def_team_sw.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")
                    self.defender_splash_team_lbl.grid_forget()

                    self.severity_lbl.grid(row=2, column=0, padx=10, pady=10, sticky="e")
                    self.severity_menu.grid(row=2, column=1, padx=10, pady=10, sticky="w")

                    self.multi_atk_lbl.grid_forget()
                    self.multi_atk_p_button.grid_forget()
                    self.multi_atk_m_button.grid_forget()

                    self.second_element_lbl.grid_forget()
                    self.second_element_menu.grid_forget()

                    self.row_fm_switch.grid(row=2, column=2, columnspan=3, padx=10, pady=10)

                    self.ailment_lbl.grid_forget()
                    self.ailment_menu.grid_forget()
                    self.ailment_chance_lbl.grid_forget()
                    self.ailment_chance_menu.grid_forget()

        def severity_menu_callback(choice:str):
            match choice:
                case "Light":
                    mp_cost = b_settings.getLAtkMp()
                case "Medium":
                    mp_cost = b_settings.getMAtkMp()
                case "Heavy":
                    mp_cost = b_settings.getHAtkMp()
                case "Severe":
                    mp_cost = b_settings.getSAtkMp()
                case "Colossal":
                    mp_cost = b_settings.getCAtkMp()

            match self.type_menu_var.get():
                case "Attack":
                    pass
                case "Power Attack":
                    pass
                case "Attack All":
                    mp_cost += b_settings.getAtkAllMpAdd()
                case "Multi Attack":
                    mp_cost += (self.multi_atk_num.get() * b_settings.getMultiattackMpAdd())
                case "Ailment Attack":
                    mp_cost += b_settings.getAilmentOneMp()
                    if self.ailment_chance_menu.get() == "Medium": mp_cost += b_settings.getAilmentChanceMpAdd()
                    elif self.ailment_chance_menu.get() == "High": mp_cost += (2 * b_settings.getAilmentChanceMpAdd())
                case "Ailment Attack All":
                    mp_cost += b_settings.getAilmentAllMp()
                    if self.ailment_chance_menu.get() == "Medium": mp_cost += b_settings.getAilmentChanceMpAdd()
                    elif self.ailment_chance_menu.get() == "High": mp_cost += (2 * b_settings.getAilmentChanceMpAdd())
                case "Drain Attack":
                    mp_cost += b_settings.getDrnSplAtkMpAdd()
                case "Splash Attack":
                    mp_cost += b_settings.getDrnSplAtkMpAdd()
                case "Row Attack":
                    mp_cost += b_settings.getRowAtkMpAdd()

            s = "MP Cost: " + str(mp_cost)
            self.mp_cost_lbl.configure(text=s)
            self.mp_cost = mp_cost

        def multi_atk_add_button():
            num = self.multi_atk_num.get()
            num += 1
            self.multi_atk_num.set(num)
            s2 = "Amount of Attacks: " + str(num)

            self.multi_atk_lbl.configure(text=s2)

            match self.severity_menu_var.get():
                case "Light":
                    mp_cost = b_settings.getLAtkMp()
                case "Medium":
                    mp_cost = b_settings.getMAtkMp()
                case "Heavy":
                    mp_cost = b_settings.getHAtkMp()
                case "Severe":
                    mp_cost = b_settings.getSAtkMp()
                case "Colossal":
                    mp_cost = b_settings.getCAtkMp()

            mp_cost += (num * b_settings.getMultiattackMpAdd())
            s = "MP Cost: " + str(mp_cost)
            self.mp_cost_lbl.configure(text=s)
            self.mp_cost = mp_cost

        def multi_atk_subtract_button():
            num = self.multi_atk_num.get()
            num -= 1
            if num < 1: num = 1
            self.multi_atk_num.set(num)
            s2 = "Amount of Attacks: " + str(num)
            
            self.multi_atk_lbl.configure(text=s2)

            match self.severity_menu_var.get():
                case "Light":
                    mp_cost = b_settings.getLAtkMp()
                case "Medium":
                    mp_cost = b_settings.getMAtkMp()
                case "Heavy":
                    mp_cost = b_settings.getHAtkMp()
                case "Severe":
                    mp_cost = b_settings.getSAtkMp()
                case "Colossal":
                    mp_cost = b_settings.getCAtkMp()

            mp_cost += (num * b_settings.getMultiattackMpAdd())
            s = "MP Cost: " + str(mp_cost)
            self.mp_cost_lbl.configure(text=s)
            self.mp_cost = mp_cost

        def def_team_sw(): 
            self.def_team_sw.configure(text=self.def_team_var.get())
            if self.def_team_var.get() == "Team A":
                def_team_lbls = master.getBattlerLabelsInList(True)
            else:
                def_team_lbls = master.getBattlerLabelsInList(False)
            self.defender_menu.configure(values = def_team_lbls)
            self.defender_menu.set("")

        def ailment_lvl_callback(choice:str):
            severity_menu_callback(self.severity_menu_var.get())

        def perform_attack():
            def phys_magic_bool():
                if self.pm_menu.get() == "Physical": return True
                else: return False

            def fm_bool():
                if self.row_fm_var.get() == "Targetting Front": return True
                else: return False

            def elem_int():
                match self.ele_menu.get():
                    case "Slash": return 0
                    case "Strike": return 1
                    case "Pierce": return 2
                    case "Fire": return 3
                    case "Water": return 4
                    case "Lightning": return 5
                    case "Earth": return 6
                    case "Wind": return 7
                    case "Other": return 8
                    case _: 
                        print("Type Error in elem_int()")
                        return 0

            def elem_int_2():
                match self.second_element_menu.get():
                    case "Slash": return 0
                    case "Strike": return 1
                    case "Pierce": return 2
                    case "Fire": return 3
                    case "Water": return 4
                    case "Lightning": return 5
                    case "Earth": return 6
                    case "Wind": return 7
                    case "Other": return 8
                    case _: 
                        print("Type Error in elem_int_2()")
                        return 0

            def severity_int():
                match self.severity_menu_var.get():
                    case "Light": return 1
                    case "Medium": return 2
                    case "Heavy": return 3
                    case "Severe": return 4
                    case "Colossal": return 5
                    case _:
                        print("Type error in severity_int.")
                        return 1

            def ailment_level():
                if self.ailment_chance_var.get() == "Low": return b_settings.getAilmentChanceL()
                elif self.ailment_chance_var.get() == "Medium": return b_settings.getAilmentChanceM()
                elif self.ailment_chance_var.get() == "High": return b_settings.getAilmentChanceH()
                else:
                    print("Error in perform attack, ailment level.")
                    return 0.5

            try:
                if self.atk_mtp_entry.get() == "": atk_mtp = 1.0
                else: atk_mtp = float(self.atk_mtp_entry.get())

                if self.agi_mtp_entry.get() == "": agi_mtp = 1.0
                else: agi_mtp = float(self.agi_mtp_entry.get())
                
                if self.crt_mtp_entry.get() == "": crt_mtp = 1.0
                else: crt_mtp = float(self.crt_mtp_entry.get())

                match self.type_menu_var.get():
                    case "Attack":
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        defender = master.findBattlerFromAll(self.defender_menu.get())
        
                        battle_info = bu.basicAttack(attacker, defender, b_settings, phys_magic_bool(), elem_int(), atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])
        
                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        master.changeBattlerInfoFromAll(self.defender_menu.get(), battle_info[1])  
                    case "Power Attack":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        defender = master.findBattlerFromAll(self.defender_menu.get())
        
                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.powerAttack(attacker, defender, b_settings, phys_magic_bool(), elem_int(), severity_int(), temp_mp_cost, False, False, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        master.changeBattlerInfoFromAll(self.defender_menu.get(), battle_info[1]) 
                    case "Attack All":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        if self.def_team_var.get() == "Team A":
                            defenders = master.getBattlersInList(True)
                        else:
                            defenders = master.getBattlersInList(False)

                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.attackAll(attacker, defenders, b_settings, phys_magic_bool(), elem_int(), severity_int(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        if self.def_team_var.get() == "Team A":
                            master.changeBattlerListInfo(True, battle_info[1])
                        else:
                            master.changeBattlerListInfo(False, battle_info[1])
                    case "Multi Attack":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        defender = master.findBattlerFromAll(self.defender_menu.get())
        
                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.multiAttack(attacker, defender, b_settings, phys_magic_bool(), elem_int(), severity_int(), self.multi_atk_num.get(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        master.changeBattlerInfoFromAll(self.defender_menu.get(), battle_info[1])  
                    case "Ailment Attack":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        defender = master.findBattlerFromAll(self.defender_menu.get())
        
                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.ailmentAttackOne(attacker, defender, b_settings, phys_magic_bool(), elem_int(), severity_int(), self.ailment_menu.get(), ailment_level(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        master.changeBattlerInfoFromAll(self.defender_menu.get(), battle_info[1])
                    case "Ailment Attack All":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        if self.def_team_var.get() == "Team A":
                            defenders = master.getBattlersInList(True)
                        else:
                            defenders = master.getBattlersInList(False)

                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.ailmentAttackAll(attacker, defenders, b_settings, phys_magic_bool(), elem_int(), severity_int(), self.ailment_menu.get(), ailment_level(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        if self.def_team_var.get() == "Team A":
                            master.changeBattlerListInfo(True, battle_info[1])
                        else:
                            master.changeBattlerListInfo(False, battle_info[1])
                    case "Drain Attack":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        defender = master.findBattlerFromAll(self.defender_menu.get())
        
                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.drainAttack(attacker, defender, b_settings, phys_magic_bool(), elem_int(), severity_int(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        master.changeBattlerInfoFromAll(self.defender_menu.get(), battle_info[1])  
                    case "Splash Attack":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        primary_defender_tag = self.defender_menu.get()
                        if self.def_team_var.get() == "Team A":
                            defenders = master.getBattlersInList(True)
                        else:
                            defenders = master.getBattlersInList(False)

                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.splashAttack(attacker, primary_defender_tag, defenders, b_settings, phys_magic_bool(), elem_int(), elem_int_2(), severity_int(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        if self.def_team_var.get() == "Team A":
                            master.changeBattlerListInfo(True, battle_info[1])
                        else:
                            master.changeBattlerListInfo(False, battle_info[1])
                    case "Row Attack":
                        temp_mp_cost = self.mp_cost
                        attacker = master.findBattlerFromAll(self.attacker_menu.get())
                        if self.def_team_var.get() == "Team A":
                            defenders = master.getBattlersInList(True)
                        else:
                            defenders = master.getBattlersInList(False)

                        if attacker.mp < self.mp_cost:
                            if self.mp_limit_var.get() == " MP Requirement Enforced ":
                                messagebox.showerror("Error", "Error. MP too low.")
                                self.destroy()
                                return
                            else:
                                temp_mp_cost = 0
                        
                        battle_info = bu.rowAttack(attacker, defenders, b_settings, phys_magic_bool(), elem_int(), severity_int(), fm_bool(), temp_mp_cost, atk_mtp, agi_mtp, crt_mtp)
                        master.log_console.configure(text=battle_info[2])

                        master.changeBattlerInfoFromAll(self.attacker_menu.get(), battle_info[0])
                        if self.def_team_var.get() == "Team A":
                            master.changeBattlerListInfo(True, battle_info[1])
                        else:
                            master.changeBattlerListInfo(False, battle_info[1])

                master.undo_redo_stack.addToUndoList()         
                self.destroy()
            except ValueError:
                messagebox.showerror("Error", "Error, the multiplier values must be float values.")
                self.destroy()

        battler_values = master.getAllBattlerLabels()

        self.attacker_lbl = ctk.CTkLabel(master=self, text="Attacker:")
        self.attacker_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        self.attacker_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.attacker_menu.set("")
        self.attacker_menu.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.defender_lbl = ctk.CTkLabel(master=self, text="Defender:")
        self.defender_lbl.grid(row=0, column=2, padx=10, pady=10, sticky="e")

        self.defender_splash_team_lbl = ctk.CTkLabel(master=self, text="Defending Team:")

        self.defender_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.defender_menu.set("")
        self.defender_menu.grid(row=0, column=3, columnspan=2, padx=10, pady=10, sticky="w")

        self.def_team_var = ctk.StringVar(value="Team A")
        self.def_team_sw = ctk.CTkSwitch(master=self, text="Team A", command=lambda: def_team_sw(), variable=self.def_team_var, onvalue="Team B", offvalue="Team A")

        self.type_lbl = ctk.CTkLabel(master=self, text="Attack Type:")
        self.type_lbl.grid(row=1, column=0, padx=10, pady=10, sticky="e")

        self.type_menu_var = ctk.StringVar(value="Attack")
        self.type_menu = ctk.CTkOptionMenu(master=self, values=["Attack", "Power Attack", "Attack All", "Multi Attack", "Ailment Attack", "Ailment Attack All", "Drain Attack", "Splash Attack", "Row Attack"], command=type_menu_callback, variable=self.type_menu_var)
        self.type_menu.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        self.pm_lbl = ctk.CTkLabel(master=self, text="Physical or Ranged:")
        self.pm_lbl.grid(row=1, column=2, padx=10, pady=10, sticky="e")

        self.pm_menu = ctk.CTkOptionMenu(master=self, values=["Physical", "Ranged"])
        self.pm_menu.grid(row=1, column=3, columnspan=2, padx=10, pady=10, sticky="w")

        self.ele_lbl = ctk.CTkLabel(master=self, text="Element:")
        self.ele_lbl.grid(row=1, column=5, padx=10, pady=10, sticky="e")

        self.ele_menu = ctk.CTkOptionMenu(master=self, values=["Slash", "Strike", "Pierce", "Fire", "Water", "Lightning", "Earth", "Wind", "Other"])
        self.ele_menu.grid(row=1, column=6, padx=10, pady=10, sticky="w")

        def mp_limit(): self.mp_limit_switch.configure(text=self.mp_limit_var.get())
        self.mp_limit_var = ctk.StringVar(value=" MP Requirement Enforced ")
        self.mp_limit_switch = ctk.CTkSwitch(master=self, text=" MP Requirement Enforced ", command=lambda: mp_limit(), variable=self.mp_limit_var, onvalue=" MP Requirement Enforced ", offvalue="MP Requirement Unenforced")

        self.atk_mtp_lbl = ctk.CTkLabel(master=self, text="Attack Multiplier")
        self.atk_mtp_lbl.grid(row=3, column=0, padx=10, pady=10, sticky="e")

        self.atk_mtp_entry = ctk.CTkEntry(master=self, placeholder_text="1.0")
        self.atk_mtp_entry.grid(row=3, column=1, padx=10, pady=10, sticky="w")

        self.agi_mtp_lbl = ctk.CTkLabel(master=self, text="Agility Multiplier")
        self.agi_mtp_lbl.grid(row=3, column=2, padx=10, pady=10, sticky="e")

        self.agi_mtp_entry = ctk.CTkEntry(master=self, placeholder_text="1.0")
        self.agi_mtp_entry.grid(row=3, column=3, columnspan=2, padx=10, pady=10, sticky="w")

        self.crt_mtp_lbl = ctk.CTkLabel(master=self, text="Crit Rate Multiplier")
        self.crt_mtp_lbl.grid(row=3, column=5, padx=10, pady=10, sticky="e")

        self.crt_mtp_entry = ctk.CTkEntry(master=self, placeholder_text="1.0")
        self.crt_mtp_entry.grid(row=3, column=6, padx=10, pady=10, sticky="w")

        self.mp_cost_lbl = ctk.CTkLabel(master=self, text="MP Cost: 0")
        self.mp_cost_lbl.grid(row=4, column=1, padx=10, pady=10, sticky="s")

        self.atk_btn = ctk.CTkButton(master=self, text="Confirm", command=perform_attack)
        self.atk_btn.grid(row=4, column=3, columnspan=2, padx=10, pady=10, sticky="s")

        self.severity_menu_var = ctk.StringVar(value="Light")
        self.severity_lbl = ctk.CTkLabel(master=self, text="Attack Severity:")
        self.severity_menu = ctk.CTkOptionMenu(master=self, values=["Light", "Medium", "Heavy", "Severe", "Colossal"], command=severity_menu_callback, variable=self.severity_menu_var)

        self.multi_atk_num = ctk.IntVar(value=3)
        self.multi_atk_lbl = ctk.CTkLabel(master=self, text="Amount of Attacks: 3")
        self.multi_atk_m_button = ctk.CTkButton(master=self, width=40, text="-", command=multi_atk_subtract_button)
        self.multi_atk_p_button = ctk.CTkButton(master=self, width=40, text="+", command=multi_atk_add_button)

        self.second_element_lbl = ctk.CTkLabel(master=self, text="Splash Element")
        self.second_element_menu = ctk.CTkOptionMenu(master=self, values=["Slash", "Strike", "Pierce", "Fire", "Water", "Lightning", "Earth", "Wind", "Other"])

        self.ailment_lbl = ctk.CTkLabel(master=self, text="Ailment:")
        self.ailment_menu = ctk.CTkOptionMenu(master=self, values=["Burn", "Frostbite", "Shock", "Heavy", "Daze", "Curse", "Charm", "Confusion", "Forget", "Rage", "Fear"])

        self.ailment_chance_var = ctk.StringVar(value="Low")
        self.ailment_chance_lbl = ctk.CTkLabel(master=self, text="Ailment Chance:")
        self.ailment_chance_menu = ctk.CTkOptionMenu(master=self, values=["Low", "Medium", "High"], command=ailment_lvl_callback, variable=self.ailment_chance_var)

        def fm_switch(): self.row_fm_switch.configure(text=self.row_fm_var.get())
        self.row_fm_var = ctk.StringVar(value="Targetting Front")
        self.row_fm_switch = ctk.CTkSwitch(master=self, text="Targetting Front", command=lambda: fm_switch(), variable=self.row_fm_var, onvalue="Targetting Front", offvalue="Targetting Back")

class HealWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Heal Menu")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.after(100, self.focus)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_columnconfigure(5, weight=1)

        def fill_name_menus():
            names = master.getAllBattlerLabels()
            self.caster_menu.configure(values=names)
            self.target_menu.configure(values=names)

            #b_names = master.getBattlerLabelsInList(False)
            #self.b_caster_menu.configure(values=b_names)
            #self.b_target_menu.configure(values=b_names)

        def a_b_switch():
            self.team_sw.configure(text=self.a_b.get())

        def heal_all_switch():
            self.heal_all_switch.configure(text=self.heal_all_var.get())
            severity_callback(self.severity_var.get())

            if self.heal_all_var.get() == "Heal One":
                self.target_menu.grid(row=0, column=3, padx=10, pady=10, sticky="w")
                self.team_sw.grid_forget()
            else:
                self.target_menu.grid_forget()
                self.team_sw.grid(row=0, column=3, padx=10, pady=10, sticky="w")

        def severity_callback(choice:str):
            match choice:
                case "Light":
                    self.mp_cost.set(value=b_settings.getLHealMp())
                case "Medium":
                    self.mp_cost.set(value=b_settings.getMHealMp())
                case "Heavy":
                    self.mp_cost.set(value=b_settings.getHHealMp())

            if(self.heal_all_var.get() == "Heal All"):
                new_mp_cost = self.mp_cost.get()
                new_mp_cost += b_settings.getHealAllMpAdd()
                self.mp_cost.set(new_mp_cost)

            s = "MP Cost: " + str(self.mp_cost.get())
            self.mp_cost_lbl.configure(text=s)

        def heal_button():
            def severity_val():
                match self.severity_var.get():
                    case "Light": return 0
                    case "Medium": return 1
                    case "Heavy": return 2
                    case _: 
                        print("Error in severity_val")
                        return 0

            if self.caster_menu.get() == "":
                messagebox.showerror("Error", "Error. Please input a caster.")
                return

            caster = master.findBattlerFromAll(self.caster_menu.get())

            if caster.mp < self.mp_cost.get():
                if self.mp_limit_var.get() == " MP Requirement Enforced ":
                    messagebox.showerror("Error", "Error. MP too low.")
                    return
                else:
                    self.mp_cost.set(0)

            if self.heal_all_var.get() == "Heal One":
                if self.target_menu.get() == "":
                    messagebox.showerror("Error", "Error. Please input a target.")
                    return

                target = master.findBattlerFromAll(self.target_menu.get())
                battle_info = bu.healOne(caster, target, b_settings, severity_val(), self.mp_cost.get())
                master.changeBattlerInfoFromAll(self.target_menu.get(), battle_info[1])
            else:
                if self.a_b.get() == "Team A":
                    targets = master.getBattlersInList(True)
                    battle_info = bu.healAll(caster, targets, b_settings, severity_val(), self.mp_cost.get())
                    master.changeBattlerInfo(self.target_menu.get(), True, battle_info[1])
                else:
                    targets = master.getBattlersInList(False)
                    battle_info = bu.healAll(caster, targets, b_settings, severity_val(), self.mp_cost.get())
                    master.changeBattlerInfo(self.target_menu.get(), False, battle_info[1])

            master.changeBattlerInfoFromAll(self.caster_menu.get(), battle_info[0])
            master.log_console.configure(text=battle_info[2])
            master.undo_redo_stack.addToUndoList()
            self.destroy()     

        self.a_b = ctk.StringVar(value="Team A")
        self.team_sw = ctk.CTkSwitch(master=self, text="Team A", command=lambda: a_b_switch(), variable=self.a_b, onvalue="Team B", offvalue="Team A")

        self.caster_lbl = ctk.CTkLabel(master=self, text="Caster:")
        self.caster_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        self.target_lbl = ctk.CTkLabel(master=self, text="Target:")
        self.target_lbl.grid(row=0, column=2, padx=10, pady=10, sticky="e")
        
        self.caster_menu = ctk.CTkOptionMenu(master=self, values=[])
        self.caster_menu.set("")
        self.caster_menu.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.target_menu = ctk.CTkOptionMenu(master=self, values=[])
        self.target_menu.set("")
        self.target_menu.grid(row=0, column=3, padx=10, pady=10, sticky="w")

        fill_name_menus()

        self.severity_var = ctk.StringVar(value="Light")
        self.severity_lbl = ctk.CTkLabel(master=self, text="Severity:")
        self.severity_lbl.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.severity_menu = ctk.CTkOptionMenu(master=self, values=["Light", "Medium", "Heavy"], command=severity_callback, variable=self.severity_var)
        self.severity_menu.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        self.heal_all_var = ctk.StringVar(value="Heal One")
        self.heal_all_switch = ctk.CTkSwitch(master=self, text="Heal One", command=heal_all_switch, variable=self.heal_all_var, onvalue="Heal All", offvalue="Heal One")
        self.heal_all_switch.grid(row=0, column=4, columnspan=2, padx=10, pady=10)

        def mp_limit(): self.mp_limit_switch.configure(text=self.mp_limit_var.get())
        self.mp_limit_var = ctk.StringVar(value=" MP Requirement Enforced ")
        self.mp_limit_switch = ctk.CTkSwitch(master=self, text=" MP Requirement Enforced ", command=lambda: mp_limit(), variable=self.mp_limit_var, onvalue=" MP Requirement Enforced ", offvalue="MP Requirement Unenforced")
        self.mp_limit_switch.grid(row=1, column=4, columnspan=2, padx=10, pady=10)

        self.mp_cost = ctk.IntVar(value=b_settings.getLHealMp())
        self.mp_cost_lbl = ctk.CTkLabel(master=self, text="MP Cost: 25")
        self.mp_cost_lbl.grid(row=2, column=1, padx=10, pady=10, sticky="s")

        self.heal_button = ctk.CTkButton(master=self, text="Confirm", command=heal_button)
        self.heal_button.grid(row=2, column=4, padx=10, pady=10, sticky="s")

class BuffWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Buff Menu")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.after(100, self.focus)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_columnconfigure(5, weight=1)

        def set_mp():
            mp_cost = b_settings.getBuffMp()

            if self.target_all_var.get() != "One":
                mp_cost += b_settings.getBuffAllMpAdd()

            match self.stat_count_var.get():
                case "2":
                    mp_cost += b_settings.getBuffExtraStatMpAdd()
                case "3":
                    mp_cost += (b_settings.getBuffExtraStatMpAdd() * 2)
                case "Reset":
                    mp_cost += b_settings.getBuffExtraStatMpAdd()

            match self.buff_lvl_var.get():
                case 2:
                    mp_cost += b_settings.getBuffLvlMpAdd()
                case 3:
                    mp_cost += (b_settings.getBuffLvlMpAdd() * 2)
                case -2:
                    mp_cost += b_settings.getBuffLvlMpAdd()
                case -3: 
                    mp_cost += (b_settings.getBuffLvlMpAdd() * 2)

            self.mp_cost.set(mp_cost)
            s = "MP Cost: " + str(mp_cost)
            self.mp_cost_lbl.configure(text=s)

        def target_all_callback(choice:str):
            if choice == "One":
                self.target_lbl.grid(row=0, column=2, padx=10, pady=10, sticky="e")
                self.target_menu.grid(row=0, column=3, padx=10, pady=10, sticky="w")
            else:
                self.target_lbl.grid_forget()
                self.target_menu.grid_forget()
            set_mp()

        def buff_lvl_callback(choice:str):
            set_mp()

        def stat_count_callback(choice:str):
            match choice:
                case "1":
                    self.stat_1_type_lbl.grid(row=1, column=2, padx=10, pady=10, sticky="e")
                    self.stat_1_type_menu.grid(row=1, column=3, padx=10, pady=10, sticky="w")

                    self.stat_2_type_lbl.grid_forget()
                    self.stat_2_type_menu.grid_forget()

                    self.buff_lvl_lbl.grid(row=1, column=4, padx=10, pady=10, sticky="e")
                    self.buff_lvl_menu.grid(row=1, column=5, padx=10, pady=10, sticky="w")

                    self.reset_buff_lbl.grid_forget()
                    self.reset_buff_switch.grid_forget()
                case "2":
                    self.stat_1_type_lbl.grid(row=1, column=2, padx=10, pady=10, sticky="e")
                    self.stat_1_type_menu.grid(row=1, column=3, padx=10, pady=10, sticky="w")

                    stat_type_menu_callback(self.stat_1_type_menu.get())
                    self.stat_2_type_lbl.grid(row=2, column=1, padx=10, pady=10, sticky="e")
                    self.stat_2_type_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")

                    self.buff_lvl_lbl.grid(row=1, column=4, padx=10, pady=10, sticky="e")
                    self.buff_lvl_menu.grid(row=1, column=5, padx=10, pady=10, sticky="w")

                    self.reset_buff_lbl.grid_forget()
                    self.reset_buff_switch.grid_forget()
                case "3":
                    self.stat_1_type_lbl.grid_forget()
                    self.stat_1_type_menu.grid_forget()

                    self.stat_2_type_lbl.grid_forget()
                    self.stat_2_type_menu.grid_forget()

                    self.buff_lvl_lbl.grid(row=1, column=4, padx=10, pady=10, sticky="e")
                    self.buff_lvl_menu.grid(row=1, column=5, padx=10, pady=10, sticky="w")

                    self.reset_buff_lbl.grid_forget()
                    self.reset_buff_switch.grid_forget()
                case "Reset":
                    self.stat_1_type_lbl.grid_forget()
                    self.stat_1_type_menu.grid_forget()

                    self.stat_2_type_lbl.grid_forget()
                    self.stat_2_type_menu.grid_forget()

                    self.buff_lvl_lbl.grid_forget()
                    self.buff_lvl_menu.grid_forget()

                    self.reset_buff_lbl.grid(row=1, column=4, padx=10, pady=10, sticky="e")
                    self.reset_buff_switch.grid(row=1, column=5, padx=10, pady=10, sticky="w")
            set_mp()

        def stat_type_menu_callback(choice:str):
            match choice:
                case "Attack Level":
                    self.stat_2_type_menu.configure(values=["Defense Level","Agility Level"])
                    if self.stat_2_type_menu.get() == "Attack Level":
                        self.stat_2_type_menu.set("Defense Level")
                case "Defense Level":
                    self.stat_2_type_menu.configure(values=["Attack Level","Agility Level"])
                    if self.stat_2_type_menu.get() == "Defense Level":
                        self.stat_2_type_menu.set("Attack Level")
                case "Agility Level":
                    self.stat_2_type_menu.configure(values=["Attack Level","Defense Level"])
                    if self.stat_2_type_menu.get() == "Agility Level":
                        self.stat_2_type_menu.set("Attack Level")

        def buff_button():
            def stat_to_int(stat_type:str):
                if stat_type == "Attack Level": return 0
                elif stat_type == "Defense Level": return 1
                elif stat_type == "Agility Level": return 2
                else:
                    print("Error in stat to int", stat_type)
                    return 0

            temp_mp_cost = self.mp_cost.get()

            if self.caster_menu.get() == "":
                if self.target_all_var.get() == "One" and self.target_menu.get() == "":
                    messagebox.showerror("Error", "Please select a caster and a target.")
                    return
                else:
                    messagebox.showerror("Error", "Please select a caster.")
                    return

            caster = master.findBattlerFromAll(self.caster_menu.get())

            if caster.mp < temp_mp_cost:
                if self.mp_limit_var.get() == " MP Requirement Enforced ":
                    messagebox.showerror("Error", "MP too low.")
                    return
                else:
                    temp_mp_cost = 0

            buff_level = self.buff_lvl_var.get()

            if self.target_all_var.get() == "One":
                target = master.findBattlerFromAll(self.target_menu.get())
                
                match self.stat_count_var.get():
                    case "1":
                        buff_type_int = stat_to_int(self.stat_1_type_menu.get())
                        
                        info = bu.buffOneStatOne(caster, target, buff_type_int, buff_level, temp_mp_cost)
                    case "2":
                        buff_type_int_1 = stat_to_int(self.stat_1_type_menu.get())
                        buff_type_int_2 = stat_to_int(self.stat_2_type_menu.get())
                                                
                        info = bu.buffTwoStatOne(caster, target, buff_type_int_1, buff_type_int_2, buff_level, temp_mp_cost)
                    case "3":
                        info = bu.buffAllStatOne(caster, target, buff_level, temp_mp_cost)
                    case "Reset":
                        if self.reset_buff_var.get() == "Buffs":
                            info = bu.resetBuffsOne(caster, target, temp_mp_cost)
                        else:
                            info = bu.resetDebuffsOne(caster, target, temp_mp_cost)

                master.changeBattlerInfoFromAll(self.caster_menu.get(), info[0])
                master.changeBattlerInfoFromAll(self.target_menu.get(), info[1])
                master.log_console.configure(text=info[2])
            else:
                if self.target_all_var.get() == "Team A": targets = master.getBattlersInList(True)
                elif self.target_all_var.get() == "Team B": targets = master.getBattlersInList(False)

                match self.stat_count_var.get():
                    case "1":
                        buff_type_int = stat_to_int(self.stat_1_type_menu.get())
                        
                        info = bu.buffOneStatAll(caster, targets, buff_type_int, buff_level, temp_mp_cost)
                    case "2":
                        buff_type_int_1 = stat_to_int(self.stat_1_type_menu.get())
                        buff_type_int_2 = stat_to_int(self.stat_2_type_menu.get())
                                                
                        info = bu.buffTwoStatAll(caster, targets, buff_type_int_1, buff_type_int_2, buff_level, temp_mp_cost)
                    case "3":
                        info = bu.buffAllStatAll(caster, targets, buff_level, temp_mp_cost)
                    case "Reset":
                        if self.reset_buff_var.get() == "Buffs":
                            info = bu.resetBuffsAll(caster, targets, temp_mp_cost)
                        else:
                            info = bu.resetDebuffsAll(caster, targets, temp_mp_cost)

                master.changeBattlerInfoFromAll(self.caster_menu.get(), info[0])
                if self.target_all_var.get() == "Team A": master.changeBattlerListInfo(True, info[1])
                else: master.changeBattlerListInfo(False, info[1])       
                master.log_console.configure(text=info[2])

            master.undo_redo_stack.addToUndoList()
            self.destroy()
                
        self.caster_lbl = ctk.CTkLabel(master=self, text="Caster:")
        self.caster_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        battler_values = master.getAllBattlerLabels()
        self.caster_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.caster_menu.set("")
        self.caster_menu.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.target_lbl = ctk.CTkLabel(master=self, text="Target:")
        self.target_lbl.grid(row=0, column=2, padx=10, pady=10, sticky="e")

        self.target_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.target_menu.set("")
        self.target_menu.grid(row=0, column=3, padx=10, pady=10, sticky="w")

        self.target_all_lbl = ctk.CTkLabel(master=self, text="Targeting:")
        self.target_all_lbl.grid(row=0, column=4, padx=10, pady=10, sticky="e")

        self.target_all_var = ctk.StringVar(value="One")
        self.target_all_menu = ctk.CTkOptionMenu(master=self, values=["One", "Team A", "Team B"], command=target_all_callback, variable=self.target_all_var)
        self.target_all_menu.grid(row=0, column=5, padx=10, pady=10, sticky="w")

        self.stat_count_lbl = ctk.CTkLabel(master=self, text="Number of Stats to Buff:")
        self.stat_count_lbl.grid(row=1, column=0, padx=10, pady=10, sticky="e")

        self.stat_count_var = ctk.StringVar(value="1")
        self.stat_count_menu = ctk.CTkOptionMenu(master=self, values=["1", "2", "3", "Reset"], command=stat_count_callback, variable=self.stat_count_var)
        self.stat_count_menu.grid(row=1, column=1, padx=10, pady=10, sticky="e")

        self.stat_1_type_lbl = ctk.CTkLabel(master=self, text="Buffing Stat:")
        self.stat_1_type_lbl.grid(row=1, column=2, padx=10, pady=10, sticky="e")

        self.stat_1_type_menu = ctk.CTkOptionMenu(master=self, values=["Attack Level", "Defense Level", "Agility Level"], command=stat_type_menu_callback)
        self.stat_1_type_menu.grid(row=1, column=3, padx=10, pady=10, sticky="w")

        self.buff_lvl_lbl = ctk.CTkLabel(master=self, text="Change Level By:")
        self.buff_lvl_lbl.grid(row=1, column=4, padx=10, pady=10, sticky="e")

        self.buff_lvl_var = ctk.IntVar(value=1)
        self.buff_lvl_menu = ctk.CTkOptionMenu(master=self, values=["1","2","3","-1","-2","-3"], command=buff_lvl_callback, variable=self.buff_lvl_var)
        self.buff_lvl_menu.grid(row=1, column=5, padx=10, pady=10, sticky="w")

        self.stat_2_type_lbl = ctk.CTkLabel(master=self, text="Buffing Second Stat:")
        self.stat_2_type_menu = ctk.CTkOptionMenu(master=self, values=["Attack Level", "Defense Level", "Agility Level"])

        self.reset_buff_lbl = ctk.CTkLabel(master=self, text="Resetting:")

        def reset_buff_callback(): self.reset_buff_switch.configure(text=self.reset_buff_var.get())
        self.reset_buff_var = ctk.StringVar(value="Buffs")
        self.reset_buff_switch = ctk.CTkSwitch(master=self, text="Buffs", command=reset_buff_callback, variable=self.reset_buff_var, onvalue="Buffs", offvalue="Debuffs")

        def mp_limit(): self.mp_limit_switch.configure(text=self.mp_limit_var.get())
        self.mp_limit_var = ctk.StringVar(value=" MP Requirement Enforced ")
        self.mp_limit_switch = ctk.CTkSwitch(master=self, text=" MP Requirement Enforced ", command=lambda: mp_limit(), variable=self.mp_limit_var, onvalue=" MP Requirement Enforced ", offvalue="MP Requirement Unenforced")
        self.mp_limit_switch.grid(row=2, column=3, padx=10, pady=10)

        self.mp_cost = ctk.IntVar(value=b_settings.getBuffMp())
        self.mp_cost_lbl = ctk.CTkLabel(master=self, text="MP Cost: 25")
        self.mp_cost_lbl.grid(row=3, column=1, padx=10, pady=10, sticky="s")

        self.confirm_btn = ctk.CTkButton(master=self, text="Confirm", command=buff_button)
        self.confirm_btn.grid(row=3, column=4, padx=10, pady=10, sticky= "sew")

class StatusWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Buff Menu")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.after(100, self.focus)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_columnconfigure(5, weight=1)

        def target_one_callback(): 
            self.target_one_switch.configure(text=self.target_one_var.get())

            if self.target_one_var.get() == "Target One":
                self.target_menu.grid(row=0, column=3, padx=10, pady=10, sticky="w")
                self.target_team_switch.grid_forget()
            else:
                self.target_menu.grid_forget()
                self.target_team_switch.grid(row=0, column=3, padx=10, pady=10, sticky="w")

            set_mp(self.status_chance_var.get())

        def set_mp(choice:str):
            mp_cost = 0
            if self.target_one_var.get() == "Target One":
                mp_cost += b_settings.getAilmentOneMp()

                match choice:
                    case "Medium":
                        mp_cost += b_settings.getAilmentMpAddOne()
                    case "High":
                        mp_cost += (2 * b_settings.getAilmentMpAddOne())
                    case "Cure":
                        mp_cost += b_settings.getAilmentMpAddOne()
            else:
                mp_cost += b_settings.getAilmentAllMp()

                match choice:
                    case "Medium":
                        mp_cost += b_settings.getAilmentMpAddAll()
                    case "High":
                        mp_cost += (2 * b_settings.getAilmentMpAddAll())
                    case "Cure":
                        mp_cost += b_settings.getAilmentMpAddAll()

            self.mp_cost.set(math.floor(mp_cost))
            s = "MP Cost: " + str(mp_cost)
            self.mp_cost_lbl.configure(text=s)

        def command_callback():
            def chance_to_float():
                if self.status_chance_var.get() == "Low": return b_settings.getAilmentChanceL()
                elif self.status_chance_var.get() == "Medium": return b_settings.getAilmentChanceM()
                elif self.status_chance_var.get() == "High": return b_settings.getAilmentChanceH()
                else:
                    print("Error in status menu, command callback, chance_to_float.")
                    return 0.3
            temp_mp_cost = self.mp_cost.get()
            
            if self.caster_menu.get() == "":
                if self.target_one_var.get() == "One" and self.target_menu.get() == "":
                    messagebox.showerror("Error", "Please select a caster and a target.")
                    return
                else:
                    messagebox.showerror("Error", "Please select a caster.")
                    return

            caster = master.findBattlerFromAll(self.caster_menu.get())

            if caster.mp < temp_mp_cost:
                if self.mp_limit_var.get() == " MP Requirement Enforced ":
                    messagebox.showerror("Error", "MP too low.")
                    return
                else:
                    temp_mp_cost = 0

            if self.target_one_var.get() == "Target One":
                target = master.findBattlerFromAll(self.target_menu.get())

                if self.status_chance_var.get() == "Cure":
                    info = bu.cureAilmentOne(caster, target, self.status_menu.get(), temp_mp_cost)
                else:
                    info = bu.ailmentInflictOne(caster, target, b_settings, self.status_menu.get(), chance_to_float(), temp_mp_cost)

                master.changeBattlerInfoFromAll(self.target_menu.get(), info[1])
            else:
                if self.target_team_var.get() == "Team A": is_a = True
                else: is_a = False

                targets = master.getBattlersInList(is_a)

                if self.status_chance_var.get() == "Cure":
                    info = bu.cureAilmentAll(caster, targets, self.status_menu.get(), temp_mp_cost)
                else:
                    info = bu.ailmentInflictAll(caster, targets, b_settings, self.status_menu.get(), chance_to_float(), temp_mp_cost)

                master.changeBattlerListInfo(is_a, info[1])   
            
            master.changeBattlerInfoFromAll(self.caster_menu.get(), info[0])    
            master.log_console.configure(text=info[2])
            master.undo_redo_stack.addToUndoList()
            self.destroy()
            
        self.caster_lbl = ctk.CTkLabel(master=self, text="Caster:")
        self.caster_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        battler_values = master.getAllBattlerLabels()
        self.caster_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.caster_menu.set("")
        self.caster_menu.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.target_lbl = ctk.CTkLabel(master=self, text="Target:")
        self.target_lbl.grid(row=0, column=2, padx=10, pady=10, sticky="e")

        self.target_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.target_menu.set("")
        self.target_menu.grid(row=0, column=3, padx=10, pady=10, sticky="w")

        def target_team_callback(): self.target_team_switch.configure(text=self.target_team_var.get())
        self.target_team_var = ctk.StringVar(value="Team A")
        self.target_team_switch = ctk.CTkSwitch(master=self, text="Team A", command=target_team_callback, variable=self.target_team_var, onvalue="Team B", offvalue="Team A")

        self.target_one_var = ctk.StringVar(value="Target One")
        self.target_one_switch = ctk.CTkSwitch(master=self, text="Target One", command=target_one_callback, variable=self.target_one_var, onvalue="Target Team", offvalue="Target One")
        self.target_one_switch.grid(row=0, column=4, columnspan=2, padx=10, pady=10)

        self.status_lbl = ctk.CTkLabel(master=self, text="Status:")
        self.status_lbl.grid(row=1, column=0, padx=10, pady=10, sticky="e")

        self.status_menu = ctk.CTkOptionMenu(master=self, values=["Burn", "Frostbite", "Shock", "Heavy", "Daze", "Poison", "Curse", "Charm", "Confusion", "Forget", "Rage", "Fear"])
        self.status_menu.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        self.status_chance_lbl = ctk.CTkLabel(master=self, text="Ailment Chance/Cure:")
        self.status_chance_lbl.grid(row=1, column=2, padx=10, pady=10, sticky="e")

        self.status_chance_var = ctk.StringVar(value="Low")
        self.status_chance_menu = ctk.CTkOptionMenu(master=self, values=["Low", "Medium", "High", "Cure"], command=set_mp, variable=self.status_chance_var)
        self.status_chance_menu.grid(row=1, column=3, padx=10, pady=10, sticky="w")

        def mp_limit(): self.mp_limit_switch.configure(text=self.mp_limit_var.get())
        self.mp_limit_var = ctk.StringVar(value=" MP Requirement Enforced ")
        self.mp_limit_switch = ctk.CTkSwitch(master=self, text=" MP Requirement Enforced ", command=lambda: mp_limit(), variable=self.mp_limit_var, onvalue=" MP Requirement Enforced ", offvalue="MP Requirement Unenforced")
        self.mp_limit_switch.grid(row=1, column=4, columnspan=2, padx=10, pady=10)

        self.mp_cost = ctk.IntVar(value=b_settings.getAilmentOneMp())
        self.mp_cost_lbl = ctk.CTkLabel(master=self, text="MP Cost: 8")
        self.mp_cost_lbl.grid(row=2, column=1, padx=10, pady=10, sticky="s")

        self.confirm_button = ctk.CTkButton(master=self, text="Confirm", command=command_callback)
        self.confirm_button.grid(row=2, column=4, padx=10, pady=10, sticky="s")

class MiscWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("Miscellaneous Menu")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.after(100, self.focus)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_columnconfigure(5, weight=1)

        def choice_callback(choice:str):
            match choice:
                case "Scan":
                    self.target_lbl.configure(text="Target Team")
                    self.target_menu.grid_forget()
                    self.target_switch.grid(row=0, column=3, padx=10, pady=10, sticky="w")

            set_mp()

        def set_mp():
            mp_cost = 0

            match self.choice_var.get():
                case "Scan":
                    mp_cost = b_settings.getScanMp()

            self.mp_cost.set(mp_cost)
            s = "MP Cost: " + str(mp_cost)
            self.mp_cost_lbl.configure(text=s)
        
        def confirm_button():
            temp_mp_cost = self.mp_cost.get()
            
            if self.caster_menu.get() == "":
                messagebox.showerror("Error", "Please select a caster.")
                return

            caster = master.findBattlerFromAll(self.caster_menu.get())
            
            if caster.mp < temp_mp_cost:
                if self.mp_limit_var.get() == " MP Requirement Enforced ":
                    messagebox.showerror("Error", "MP too low.")
                    return
                else:
                    temp_mp_cost = 0

            match self.choice_var.get():
                case "Scan":
                    if self.target_team_var == "Team A":
                        targets = master.getBattlersInList(True)
                    else:
                        targets = master.getBattlersInList(False)

                    info = bu.targetScan(caster, targets, temp_mp_cost)
                    master.changeBattlerInfoFromAll(self.caster_menu.get(), info[0])
                    master.log_console.configure(text=info[1])

            master.undo_redo_stack.addToUndoList()
            self.destroy()

        self.caster_lbl = ctk.CTkLabel(master=self, text="Caster:")
        self.caster_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        battler_values = master.getAllBattlerLabels()
        self.caster_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.caster_menu.set("")
        self.caster_menu.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.target_lbl = ctk.CTkLabel(master=self, text="Target Team:")
        self.target_lbl.grid(row=0, column=2, padx=10, pady=10, sticky="e")

        self.target_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
        self.target_menu.set("")

        def target_team_sw(): self.target_switch.configure(text=self.target_team_var.get())
        self.target_team_var = ctk.StringVar(value="Team A")
        self.target_switch = ctk.CTkSwitch(master=self, text="Team A", command=target_team_sw, variable=self.target_team_var, offvalue="Team A", onvalue="Team B")
        self.target_switch.grid(row=0, column=3, padx=10, pady=10, sticky="w")

        self.choice_lbl = ctk.CTkLabel(master=self, text="Choice:")
        self.choice_lbl.grid(row=1, column=0, padx=10, pady=10, sticky="e")

        self.choice_var = ctk.StringVar(value="Scan")
        self.choice_menu = ctk.CTkOptionMenu(master=self, values=["Scan"], command=choice_callback, variable=self.choice_var)
        self.choice_menu.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        def mp_limit(): self.mp_limit_switch.configure(text=self.mp_limit_var.get())
        self.mp_limit_var = ctk.StringVar(value=" MP Requirement Enforced ")
        self.mp_limit_switch = ctk.CTkSwitch(master=self, text=" MP Requirement Enforced ", command=lambda: mp_limit(), variable=self.mp_limit_var, onvalue=" MP Requirement Enforced ", offvalue="MP Requirement Unenforced")
        self.mp_limit_switch.grid(row=3, column=1, padx=10, pady=10, sticky="s")

        self.mp_cost = ctk.IntVar(value=b_settings.getScanMp())
        self.mp_cost_lbl = ctk.CTkLabel(master=self, text="MP Cost: 15")
        self.mp_cost_lbl.grid(row=3, column=2, padx=10, pady=10, sticky="s")

        self.confirm_btn = ctk.CTkButton(master=self, text="Confirm", command=confirm_button)
        self.confirm_btn.grid(row=3, column=4, padx=10, pady=10, sticky= "sew")

class DebugWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
            super().__init__(master, **kwargs)
    
            self.title("Debug/Items Menu")
            self.geometry("1280x720")
            self.iconbitmap(ico_path)
    
            self.after(100, self.focus)

            self.grid_rowconfigure(0, weight=1)
            self.grid_rowconfigure(1, weight=1)
            self.grid_rowconfigure(2, weight=1)
            self.grid_columnconfigure(0, weight=1)
            self.grid_columnconfigure(1, weight=1)
            self.grid_columnconfigure(2, weight=4)
            self.grid_columnconfigure(3, weight=4)
            self.grid_columnconfigure(4, weight=4)
            self.grid_columnconfigure(5, weight=4)
            self.grid_columnconfigure(6, weight=4)

            def target_all_callback():
                self.target_all_switch.configure(text=self.target_all_var.get())

                if self.target_all_var.get() == "Target One":
                    self.target_menu.grid(row=0, column=2, padx=10, pady=10, sticky="w")
                    self.target_team_switch.grid_forget()
                else:
                    self.target_menu.grid_forget()
                    self.target_team_switch.grid(row=0, column=2, padx=10, pady=10, sticky="w")

            def choice_callback(choice:str):
                match choice:
                    case "HP/MP":
                        self.choice_2_lbl.configure(text="HP/MP Choice:")
                        self.hpmp_menu.grid(row=1, column=4, padx=10, pady=10, sticky="w")
                        self.overheal_switch.grid(row=1, column=5, columnspan=2, padx=10, pady=10)
                        self.num_perc_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")
                        self.stat_menu.grid_forget()
                        self.resistances_menu.grid_forget()
                        self.plus_minus_equal_menu.grid(row=2, column=0, padx=10, pady=10)
                        self.entry.grid(row=2, column=1, padx=10, pady=10)
                        self.num_perc_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")
                        self.resist_lbl.grid_forget()
                        self.resist_lvl_menu.grid_forget()
                        self.status_menu.grid_forget()
                        self.status_lbl.grid_forget()
                        self.status_change_menu.grid_forget()
                    case "Stats":
                        self.choice_2_lbl.configure(text="Stat Choice:")
                        self.hpmp_menu.grid_forget()
                        self.overheal_switch.grid_forget()
                        self.stat_menu.grid(row=1, column=4, padx=10, pady=10, sticky="w")
                        self.resistances_menu.grid_forget()
                        self.plus_minus_equal_menu.grid(row=2, column=0, padx=10, pady=10)
                        self.entry.grid(row=2, column=1, padx=10, pady=10)
                        self.num_perc_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")
                        self.resist_lbl.grid_forget()
                        self.resist_lvl_menu.grid_forget()
                        self.status_menu.grid_forget()
                        self.status_lbl.grid_forget()
                        self.status_change_menu.grid_forget()
                    case "Resistances":
                        self.choice_2_lbl.configure(text="Resistance Choice:")
                        self.hpmp_menu.grid_forget()
                        self.overheal_switch.grid_forget()
                        self.stat_menu.grid_forget()
                        self.resistances_menu.grid(row=1, column=4, padx=10, pady=10, sticky="w")
                        self.plus_minus_equal_menu.grid_forget()
                        self.entry.grid_forget()
                        self.num_perc_menu.grid_forget()
                        self.resist_lbl.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="e")
                        self.resist_lvl_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")
                        self.status_menu.grid_forget()
                        self.status_lbl.grid_forget()
                        self.status_change_menu.grid_forget()
                    case "Status":
                        self.choice_2_lbl.configure(text="Status Choice:")
                        self.hpmp_menu.grid_forget()
                        self.overheal_switch.grid_forget()
                        self.stat_menu.grid_forget()
                        self.resistances_menu.grid_forget()
                        self.plus_minus_equal_menu.grid_forget()
                        self.entry.grid_forget()
                        self.num_perc_menu.grid_forget()
                        self.resist_lbl.grid_forget()
                        self.resist_lvl_menu.grid_forget()
                        self.status_menu.grid(row=1, column=4, padx=10, pady=10, sticky="w")
                        self.status_lbl.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="e")
                        self.status_change_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")

            def hpmp_menu_callback(choice:str):
                if choice=="HP" or choice=="MP":
                    self.overheal_switch.grid(row=1, column=5, columnspan=2, padx=10, pady=10)
                else:
                    self.overheal_switch.grid_forget()

            def confirm_button():
                if self.target_menu.get() == "" and self.target_all_var.get() == "Target One":
                    messagebox.showerror("Error", "Please select a target.")
                    return

                match self.choice_var.get():
                    case "HP/MP":
                        try:
                            int_value = int(self.entry_var.get())
                        except (ValueError, TypeError):
                            messagebox.showerror("Error", "Error. Entry field must be an integer.")
                            return

                        def changeHpMp(target:"bu.Battler", type:str, operation:str, num_or_perc:str):
                            s = ""
                            percent_start_value = int_value * 0.01

                            if type == "HP":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.hp += int_value
                                        s += target.name + " gained " + str(int_value) + " HP."
                                    else:
                                        percent_value = percent_start_value
                                        target.hp += percent_value * target.max_hp
                                        target.hp = math.floor(target.hp)
                                        s += target.name + " gained " + str(int_value) + "% HP."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.hp -= int_value
                                        s += target.name + " lost " + str(int_value) + " HP."
                                    else:
                                        percent_value = percent_start_value
                                        target.hp -= percent_value * target.max_hp
                                        target.hp = math.floor(target.hp)
                                        s += target.name + " lost " + str(int_value) + "% HP."
                                else:
                                    if num_or_perc == "Number":
                                        target.hp = int_value
                                        s += target.name + " has " + str(int_value) + " HP."
                                    else:
                                        percent_value = percent_start_value
                                        target.hp = percent_value * target.max_hp
                                        target.hp = math.floor(target.hp)
                                        s += target.name + " has " + str(int_value) + "% HP."
                            elif type == "MP":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.mp += int_value
                                        s += target.name + " gained " + str(int_value) + " MP."
                                    else:
                                        percent_value = percent_start_value
                                        target.mp += percent_value * target.max_mp
                                        target.mp = math.floor(target.mp)
                                        s += target.name + " gained " + str(int_value) + "% MP."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.mp -= int_value
                                        s += target.name + " lost " + str(int_value) + " MP."
                                    else:
                                        percent_value = percent_start_value
                                        target.mp -= percent_value * target.max_mp
                                        target.mp = math.floor(target.mp)
                                        s += target.name + " lost " + str(int_value) + "% MP."
                                else:
                                    if num_or_perc == "Number":
                                        target.mp = int_value
                                        s += target.name + " has " + str(int_value) + " MP."
                                    else:
                                        percent_value = percent_start_value
                                        target.mp = percent_value * target.max_mp
                                        target.mp = math.floor(target.mp)
                                        s += target.name + " has " + str(int_value) + "% MP."
                            elif type == "MaxHP":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.max_hp += int_value
                                        s += target.name + " gained " + str(int_value) + " Max HP."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.max_hp *= percent_value
                                        target.max_hp = math.floor(target.max_hp)
                                        s += target.name + " gained " + str(int_value) + "% Max HP."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.max_hp -= int_value
                                        s += target.name + " lost " + str(int_value) + " Max HP."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.max_hp *= percent_value
                                        target.max_hp = math.floor(target.max_hp)
                                        s += target.name + " lost " + str(int_value) + "% Max HP."
                                else:
                                    if num_or_perc == "Number":
                                        target.max_hp = int_value
                                        s += target.name + " has " + str(int_value) + " Max HP."
                                    else:
                                        percent_value = percent_start_value
                                        target.max_hp *= percent_value
                                        target.max_hp = math.floor(target.max_hp)
                                        s += target.name + " has " + str(int_value) + "% Max HP."
                            elif type == "MaxMP":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.max_mp += int_value
                                        s += target.name + " gained " + str(int_value) + " Max MP."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.max_mp *= percent_value
                                        target.max_mp = math.floor(target.max_mp)
                                        s += target.name + " gained " + str(int_value) + "% Max MP."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.max_mp -= int_value
                                        s += target.name + " lost " + str(int_value) + " Max MP."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.max_mp *= percent_value
                                        target.max_mp = math.floor(target.max_mp)
                                        s += target.name + " lost " + str(int_value) + "% Max MP."
                                else:
                                    if num_or_perc == "Number":
                                        target.max_mp = int_value
                                        s += target.name + " has " + str(int_value) + " Max MP."
                                    else:
                                        percent_value = percent_start_value
                                        target.max_mp *= percent_value
                                        target.max_mp = math.floor(target.max_mp)
                                        s += target.name + " has " + str(int_value) + "% Max MP."
                            return [target, s]

                        if self.target_all_var.get() == "Target One":
                            target = master.findBattlerFromAll(self.target_menu.get())

                            info = changeHpMp(target, self.hpmp_menu.get(), self.plus_minus_equal_menu.get(), self.num_perc_menu.get())

                            if self.overheal_var.get() == "No Overheal" and (self.hpmp_menu.get() == "HP" or self.hpmp_menu.get() == "MP"):
                                info[0].equalizeHpMp()

                            master.changeBattlerInfoFromAll(self.target_menu.get(), info[0])
                            master.log_console.configure(text=info[1])
                        else:
                            if self.target_team_var.get() == "Team A":
                                is_a = True
                            else:
                                is_a = False

                            targets = master.getBattlersInList(is_a)
                            new_battlers = []
                            s = ""
                            for target in targets:
                                temp_info = changeHpMp(target, self.hpmp_menu.get(), self.plus_minus_equal_menu.get(), self.num_perc_menu.get())

                                if self.overheal_var.get() == "No Overheal" and (self.hpmp_menu.get() == "HP" or self.hpmp_menu.get() == "MP"):
                                    temp_info[0].equalizeHpMp()

                                new_battlers.append(temp_info[0])
                                s += temp_info[1] + "\n"

                            master.changeBattlerListInfo(is_a, new_battlers)
                            master.log_console.configure(text=s)     
                    case "Stats":
                        try:
                            int_value = int(self.entry_var.get())
                        except (ValueError, TypeError):
                            messagebox.showerror("Error", "Error. Entry field must be an integer.")
                            return

                        def changeStat(target:"bu.Battler", type:str, operation:str, num_or_perc:str):
                            s = ""
                            percent_start_value = int_value * 0.01

                            if type=="Strength":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.strength += int_value
                                        s += target.name + " gained " + str(int_value) + " strength. Now at " + str(target.strength) + " strength."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.strength *= percent_value
                                        target.strength = math.floor(target.strength)
                                        s += target.name + " gained " + str(int_value) + "% Strength. Now at " + str(target.strength) + " strength."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.strength -= int_value
                                        s += target.name + " lost " + str(int_value) + " strength. Now at " + str(target.strength) + " strength."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.strength *= percent_value
                                        target.strength = math.floor(target.strength)
                                        s += target.name + " lost " + str(int_value) + "% Strength. Now at " + str(target.strength) + " strength."
                                else:
                                    if num_or_perc == "Number":
                                        target.strength = int_value
                                        s += target.name + " has " + str(int_value) + " strength."
                                    else:
                                        percent_value = percent_start_value
                                        target.strength *= percent_value
                                        target.strength = math.floor(target.strength)
                                        s += target.name + " has " + str(int_value) + "% Strength. Now at " + str(target.strength) + " strength."
                            elif type=="Magic":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.magic += int_value
                                        s += target.name + " gained " + str(int_value) + " magic. Now at " + str(target.magic) + " magic."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.magic *= percent_value
                                        target.magic = math.floor(target.magic)
                                        s += target.name + " gained " + str(int_value) + "% Magic. Now at " + str(target.magic) + " magic."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.magic -= int_value
                                        s += target.name + " lost " + str(int_value) + " magic. Now at " + str(target.magic) + " magic."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.magic *= percent_value
                                        target.magic = math.floor(target.magic)
                                        s += target.name + " lost " + str(int_value) + "% Magic. Now at " + str(target.magic) + " magic."
                                else:
                                    if num_or_perc == "Number":
                                        target.magic = int_value
                                        s += target.name + " has " + str(int_value) + " magic."
                                    else:
                                        percent_value = percent_start_value
                                        target.magic *= percent_value
                                        target.magic = math.floor(target.magic)
                                        s += target.name + " has " + str(int_value) + "% Magic. Now at " + str(target.magic) + " magic."
                            elif type=="Defense":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.defense += int_value
                                        s += target.name + " gained " + str(int_value) + " defense. Now at " + str(target.defense) + " defense."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.defense *= percent_value
                                        target.defense = math.floor(target.defense)
                                        s += target.name + " gained " + str(int_value) + "% Defense. Now at " + str(target.defense) + " defense."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.defense -= int_value
                                        s += target.name + " lost " + str(int_value) + " defense. Now at " + str(target.defense) + " defense."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.defense *= percent_value
                                        target.defense = math.floor(target.defense)
                                        s += target.name + " lost " + str(int_value) + "% Defense. Now at " + str(target.defense) + " defense."
                                else:
                                    if num_or_perc == "Number":
                                        target.defense = int_value
                                        s += target.name + " has " + str(int_value) + " defense."
                                    else:
                                        percent_value = percent_start_value
                                        target.defense *= percent_value
                                        target.defense = math.floor(target.defense)
                                        s += target.name + " has " + str(int_value) + "% Defense. Now at " + str(target.defense) + " defense."
                            elif type=="Agility":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.agility += int_value
                                        s += target.name + " gained " + str(int_value) + " agility. Now at " + str(target.agility) + " agility."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.agility *= percent_value
                                        target.agility = math.floor(target.agility)
                                        s += target.name + " gained " + str(int_value) + "% Agility. Now at " + str(target.agility) + " agility."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.agility -= int_value
                                        s += target.name + " lost " + str(int_value) + " agility. Now at " + str(target.agility) + " agility."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.agility *= percent_value
                                        target.agility = math.floor(target.agility)
                                        s += target.name + " lost " + str(int_value) + "% Agility. Now at " + str(target.agility) + " agility."
                                else:
                                    if num_or_perc == "Number":
                                        target.agility = int_value
                                        s += target.name + " has " + str(int_value) + " agility."
                                    else:
                                        percent_value = percent_start_value
                                        target.agility *= percent_value
                                        target.agility = math.floor(target.agility)
                                        s += target.name + " has " + str(int_value) + "% Agility. Now at " + str(target.agility) + " agility."
                            elif type=="Luck":
                                if operation == "+":
                                    if num_or_perc == "Number":
                                        target.luck += int_value
                                        s += target.name + " gained " + str(int_value) + " luck. Now at " + str(target.luck) + " luck."
                                    else:
                                        percent_value = percent_start_value + 1
                                        target.luck *= percent_value
                                        target.luck = math.floor(target.luck)
                                        s += target.name + " gained " + str(int_value) + "%% Luck. Now at " + str(target.luck) + " luck."
                                elif operation == "-":
                                    if num_or_perc == "Number":
                                        target.luck -= int_value
                                        s += target.name + " lost " + str(int_value) + " luck. Now at " + str(target.luck) + " luck."
                                    else:
                                        percent_value = 1 - percent_start_value
                                        target.luck *= percent_value
                                        target.luck = math.floor(target.luck)
                                        s += target.name + " lost " + str(int_value) + "%% Luck. Now at " + str(target.luck) + " luck."
                                else:
                                    if num_or_perc == "Number":
                                        target.luck = int_value
                                        s += target.name + " has " + str(int_value) + " luck."
                                    else:
                                        percent_value = percent_start_value
                                        target.luck *= percent_value
                                        target.luck = math.floor(target.luck)
                                        s += target.name + " has " + str(int_value) + "%% Luck. Now at " + str(target.luck) + " luck."
                            return [target, s]

                        if self.target_all_var.get() == "Target One":
                            target = master.findBattlerFromAll(self.target_menu.get())

                            info = changeStat(target, self.stat_menu.get(), self.plus_minus_equal_menu.get(), self.num_perc_menu.get())

                            master.changeBattlerInfoFromAll(self.target_menu.get(), info[0])
                            master.log_console.configure(text=info[1])
                        else:
                            if self.target_team_var.get() == "Team A":
                                is_a = True
                            else:
                                is_a = False

                            targets = master.getBattlersInList(is_a)
                            new_battlers = []
                            s = ""
                            for target in targets:
                                temp_info = changeStat(target, self.stat_menu.get(), self.plus_minus_equal_menu.get(), self.num_perc_menu.get())

                                new_battlers.append(temp_info[0])
                                s += temp_info[1] + "\n"

                            master.changeBattlerListInfo(is_a, new_battlers)
                            master.log_console.configure(text=s)
                    case "Resistances":
                        def changeResistance(target:"bu.Battler", resist:str, resist_lvl:str):
                            s = ""

                            if resist == "Slash":
                                if resist_lvl == "Normal":
                                    target.slash_resist = 0
                                    s += target.name + "'s slash resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.slash_resist = 1
                                    s += target.name + "'s slash resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.slash_resist = 2
                                    s += target.name + "'s slash resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.slash_resist = 3
                                    s += target.name + "'s slash resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.slash_resist = 4
                                    s += target.name + "'s slash resistance is Reflect."
                                else:
                                    target.slash_resist = 5
                                    s += target.name + "'s slash resistance is Drain."
                            elif resist == "Strike":
                                if resist_lvl == "Normal":
                                    target.strike_resist = 0
                                    s += target.name + "'s strike resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.strike_resist = 1
                                    s += target.name + "'s strike resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.strike_resist = 2
                                    s += target.name + "'s strike resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.strike_resist = 3
                                    s += target.name + "'s strike resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.strike_resist = 4
                                    s += target.name + "'s strike resistance is Reflect."
                                else:
                                    target.strike_resist = 5
                                    s += target.name + "'s strike resistance is Drain."
                            elif resist == "Pierce":
                                if resist_lvl == "Normal":
                                    target.pierce_resist = 0
                                    s += target.name + "'s pierce resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.pierce_resist = 1
                                    s += target.name + "'s pierce resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.pierce_resist = 2
                                    s += target.name + "'s pierce resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.pierce_resist = 3
                                    s += target.name + "'s pierce resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.pierce_resist = 4
                                    s += target.name + "'s pierce resistance is Reflect."
                                else:
                                    target.pierce_resist = 5
                                    s += target.name + "'s pierce resistance is Drain."
                            elif resist == "Fire":
                                if resist_lvl == "Normal":
                                    target.fire_resist = 0
                                    s += target.name + "'s fire resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.fire_resist = 1
                                    s += target.name + "'s fire resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.fire_resist = 2
                                    s += target.name + "'s fire resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.fire_resist = 3
                                    s += target.name + "'s fire resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.fire_resist = 4
                                    s += target.name + "'s fire resistance is Reflect."
                                else:
                                    target.fire_resist = 5
                                    s += target.name + "'s fire resistance is Drain."
                            elif resist == "Water":
                                if resist_lvl == "Normal":
                                    target.water_resist = 0
                                    s += target.name + "'s water resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.water_resist = 1
                                    s += target.name + "'s water resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.water_resist = 2
                                    s += target.name + "'s water resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.water_resist = 3
                                    s += target.name + "'s water resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.water_resist = 4
                                    s += target.name + "'s water resistance is Reflect."
                                else:
                                    target.water_resist = 5
                                    s += target.name + "'s water resistance is Drain."
                            elif resist == "Lightning":
                                if resist_lvl == "Normal":
                                    target.lightning_resist = 0
                                    s += target.name + "'s lightning resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.lightning_resist = 1
                                    s += target.name + "'s lightning resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.lightning_resist = 2
                                    s += target.name + "'s lightning resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.lightning_resist = 3
                                    s += target.name + "'s lightning resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.lightning_resist = 4
                                    s += target.name + "'s lightning resistance is Reflect."
                                else:
                                    target.lightning_resist = 5
                                    s += target.name + "'s lightning resistance is Drain."
                            elif resist == "Earth":
                                if resist_lvl == "Normal":
                                    target.earth_resist = 0
                                    s += target.name + "'s earth resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.earth_resist = 1
                                    s += target.name + "'s earth resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.earth_resist = 2
                                    s += target.name + "'s earth resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.earth_resist = 3
                                    s += target.name + "'s earth resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.earth_resist = 4
                                    s += target.name + "'s earth resistance is Reflect."
                                else:
                                    target.earth_resist = 5
                                    s += target.name + "'s earth resistance is Drain."
                            elif resist == "Wind":
                                if resist_lvl == "Normal":
                                    target.wind_resist = 0
                                    s += target.name + "'s wind resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.wind_resist = 1
                                    s += target.name + "'s wind resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.wind_resist = 2
                                    s += target.name + "'s wind resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.wind_resist = 3
                                    s += target.name + "'s wind resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.wind_resist = 4
                                    s += target.name + "'s wind resistance is Reflect."
                                else:
                                    target.wind_resist = 5
                                    s += target.name + "'s wind resistance is Drain."
                            else:
                                if resist_lvl == "Normal":
                                    target.other_resist = 0
                                    s += target.name + "'s other resistance is Normal."
                                elif resist_lvl == "Weak":
                                    target.other_resist = 1
                                    s += target.name + "'s other resistance is Weak."
                                elif resist_lvl == "Resist":
                                    target.other_resist = 2
                                    s += target.name + "'s other resistance is Resistant."
                                elif resist_lvl == "Null":
                                    target.other_resist = 3
                                    s += target.name + "'s other resistance is Null."
                                elif resist_lvl == "Reflect":
                                    target.other_resist = 4
                                    s += target.name + "'s other resistance is Reflect."
                                else:
                                    target.other_resist = 5
                                    s += target.name + "'s other resistance is Drain."
                            return [target, s]

                        if self.target_all_var.get() == "Target One":
                            target = master.findBattlerFromAll(self.target_menu.get())

                            info = changeResistance(target, self.resistances_menu.get(), self.resist_lvl_menu.get())

                            master.changeBattlerInfoFromAll(self.target_menu.get(), info[0])
                            master.log_console.configure(text=info[1])
                        else:
                            if self.target_team_var.get() == "Team A":
                                is_a = True
                            else:
                                is_a = False

                            targets = master.getBattlersInList(is_a)
                            new_battlers = []
                            s = ""
                            for target in targets:
                                temp_info = changeResistance(target, self.resistances_menu.get(), self.resist_lvl_menu.get())

                                new_battlers.append(temp_info[0])
                                s += temp_info[1] + "\n"

                            master.changeBattlerListInfo(is_a, new_battlers)
                            master.log_console.configure(text=s)
                    case "Status":
                        def changeStatus(target:"bu.Battler", status:str, status_action:str):
                            s = ""

                            if status == "None":
                                target.status = "None"
                                s += target.name + "'s status was set to None."
                            else:
                                if status_action == "Inflict":
                                    target.status = status
                                    s += target.name + "'s status was set to " + status + "."
                                else:
                                    if target.status == status:
                                        target.status = "None"
                                        s += target.name + "'s was cured of " + status + "."
                                    else:
                                        s += target.name + " did not have " + status + ", and remained the same."

                            return [target, s]

                        if self.target_all_var.get() == "Target One":
                            target = master.findBattlerFromAll(self.target_menu.get())

                            info = changeStatus(target, self.status_menu.get(), self.status_change_menu.get())

                            master.changeBattlerInfoFromAll(self.target_menu.get(), info[0])
                            master.log_console.configure(text=info[1])
                        else:
                            if self.target_team_var.get() == "Team A":
                                is_a = True
                            else:
                                is_a = False

                            targets = master.getBattlersInList(is_a)
                            new_battlers = []
                            s = ""
                            for target in targets:
                                temp_info = changeStatus(target, self.status_menu.get(), self.status_change_menu.get())

                                new_battlers.append(temp_info[0])
                                s += temp_info[1] + "\n"

                            master.changeBattlerListInfo(is_a, new_battlers)
                            master.log_console.configure(text=s)
                master.undo_redo_stack.addToUndoList()
                self.destroy() 

            self.target_lbl = ctk.CTkLabel(master=self, text="Target:")
            self.target_lbl.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="e")

            battler_values = master.getAllBattlerLabels()
            self.target_menu = ctk.CTkOptionMenu(master=self, values=battler_values)
            self.target_menu.set("")
            self.target_menu.grid(row=0, column=2, padx=10, pady=10, sticky="w")

            def team_switch(): self.target_team_switch.configure(text=self.target_team_var.get())
            self.target_team_var = ctk.StringVar(value="Team A")
            self.target_team_switch = ctk.CTkSwitch(master=self, text="Team A", command=team_switch, variable=self.target_team_var, onvalue="Team B", offvalue="Team A")

            self.target_all_var = ctk.StringVar(value="Target One")
            self.target_all_switch = ctk.CTkSwitch(master=self, text="Target One", command=target_all_callback, variable=self.target_all_var, onvalue="Target Team", offvalue="Target One")
            self.target_all_switch.grid(row=0, column=5, columnspan=2, padx=10, pady=10)

            self.choice_lbl = ctk.CTkLabel(master=self, text="Changing:")
            self.choice_lbl.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="e")

            self.choice_var = ctk.StringVar(value="HP/MP")
            self.choice_menu = ctk.CTkOptionMenu(master=self, values=["HP/MP", "Stats", "Resistances", "Status"], command=choice_callback, variable=self.choice_var)
            self.choice_menu.grid(row=1, column=2, padx=10, pady=10, sticky="w")

            self.choice_2_lbl = ctk.CTkLabel(master=self, text="HP/MP Choice:")
            self.choice_2_lbl.grid(row=1, column=3, padx=10, pady=10, sticky="e")

            self.hpmp_var = ctk.StringVar(value="HP")
            self.hpmp_menu = ctk.CTkOptionMenu(master=self, values=["HP", "MP", "MaxHP", "MaxMP"], command=hpmp_menu_callback, variable=self.hpmp_var)
            self.hpmp_menu.grid(row=1, column=4, padx=10, pady=10, sticky="w")

            self.stat_menu = ctk.CTkOptionMenu(master=self, values=["Strength", "Magic", "Defense", "Agility", "Luck"])

            self.resistances_menu = ctk.CTkOptionMenu(master=self, values=["Slash", "Strike", "Pierce", "Fire", "Water", "Lightning", "Earth", "Wind", "Other"])

            self.status_menu = ctk.CTkOptionMenu(master=self, values=["None", "Burn", "Frostbite", "Shock", "Heavy", "Daze", "Poison", "Curse", "Charm", "Confusion", "Forget", "Rage", "Fear"])

            def overheal_switch(): self.overheal_switch.configure(text=self.overheal_var.get())
            self.overheal_var = ctk.StringVar(value="No Overheal")
            self.overheal_switch = ctk.CTkSwitch(master=self, text="No Overheal", command=overheal_switch, variable=self.overheal_var, onvalue="Overheal", offvalue="No Overheal")
            self.overheal_switch.grid(row=1, column=5, columnspan=2, padx=10, pady=10)

            self.plus_minus_equal_menu = ctk.CTkOptionMenu(master=self, values=["+", "-", "="], width=50)
            self.plus_minus_equal_menu.grid(row=2, column=0, padx=10, pady=10)

            self.entry_var = ctk.StringVar(value="")
            self.entry = ctk.CTkEntry(master=self, placeholder_text="Integer Only", textvariable=self.entry_var, width=100)
            self.entry.grid(row=2, column=1, padx=10, pady=10)

            self.num_perc_menu = ctk.CTkOptionMenu(master=self, values=["Number", "Percent"])
            self.num_perc_menu.grid(row=2, column=2, padx=10, pady=10, sticky="w")

            self.resist_lbl = ctk.CTkLabel(master=self, text="Resistance Level:")

            self.resist_lvl_menu = ctk.CTkOptionMenu(master=self, values=["Normal", "Weak", "Resist", "Null", "Reflect", "Drain"])

            self.status_lbl = ctk.CTkLabel(master=self, text="Status Change:")

            self.status_change_menu = ctk.CTkOptionMenu(master=self, values=["Inflict", "Remove"])

            self.confirm_button = ctk.CTkButton(master=self, text="Confirm", command=confirm_button)
            self.confirm_button.grid(row=2, column=4, columnspan=2, padx=10, pady=10)

class RngWindow(ctk.CTkToplevel):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.title("RNG Menu")
        self.geometry("1280x720")
        self.iconbitmap(ico_path)

        self.after(100, self.focus)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=4)

        def confirm_callback():
            try:
                float_value = float(self.perc_var.get())
            except (ValueError, TypeError):
                messagebox.showerror("Error", "Error. Entry field must be an float/decimal.")
                return

            perc_value = float_value * 0.01

            chance_num = random.uniform(0.0, 1.0)

            if chance_num<=perc_value: 
                self.result_lbl.configure(text="Result: Pass")
            else:
                self.result_lbl.configure(text="Result: Fail")

        self.perc_lbl = ctk.CTkLabel(master=self, text="Input Probability to Roll")
        self.perc_lbl.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        self.perc_var = ctk.StringVar(value="")
        self.perc_entry = ctk.CTkEntry(master=self, textvariable=self.perc_var)
        self.perc_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.confirm_btn = ctk.CTkButton(master=self, text="Roll", command=lambda: confirm_callback())
        self.confirm_btn.grid(row=1, column=1, padx=10, pady=10)

        self.result_lbl = ctk.CTkLabel(master=self, text="Result")
        self.result_lbl.grid(row=0, column=2, padx=10, pady=10)

class App(ctk.CTk):
    class UndoRedoStack():
        def __init__(self, App):
            self.undoBattleList = [] #A_battlers, B_battlers, A_inactive_battlers, B_inactive_battlers
            self.redoBattleList = []
            self.app = App

        def printDebug(self, b_list):
            def printBattler(battler:"bu.Battler"):
                s = ""
                s += battler.label + ", HP: " + str(battler.hp) + ", MP: " + str(battler.mp) + "; "
                return s

            s = "Undo Size: " + str(len(self.undoBattleList)) + ", Redo Size : " + str(len(self.redoBattleList)) + "\n"
            for i in range(len(self.redoBattleList)):
                s += "Stack Element " + str(i) + ", A Active: "
                for b in b_list[0]:
                    s += printBattler(b)
                s += " | "
                s += "B Active: "
                for b in b_list[1]:
                    s += printBattler(b)
                s += " || "
            #s += "\nA Inactive: "
            #for b in b_list[2]:
                #s += printBattler(b)
            #s += "\nB Inactive: "
            #for b in b_list[3]:
                #s += printBattler(b)
            s += "\n"
            print(s)

        def addToUndoList(self):
            a_battlers = self.app.getBattlersInList(True)
            b_battlers = self.app.getBattlersInList(False)
            console_log = self.app.log_console.cget("text")

            b_list = [a_battlers, b_battlers, self.app.a_inactive_battlers, self.app.b_inactive_battlers, console_log]
            b_list2 = copy.deepcopy(b_list)
            self.undoBattleList.append(b_list2)

            self.redoBattleList = []

            if len(self.undoBattleList) >= b_settings.getMaxUndos():
                self.undoBattleList.pop(0)

        def undoButton(self):
            if len(self.undoBattleList) > 0:
                redo_list = self.undoBattleList.pop()
                b_list = self.undoBattleList[-1]
                self.redoBattleList.append(redo_list)
                App.undoRedoChangeBattlers(self.app, b_list)

        def redoButton(self):
            if len(self.redoBattleList) > 0:
                undo_list = self.redoBattleList.pop()
                #b_list = self.redoBattleList[-1]
                self.undoBattleList.append(undo_list)
                App.undoRedoChangeBattlers(self.app, undo_list)

    def __init__(self):
        super().__init__()

        self.a_battler_containers = []
        self.b_battler_containers = []

        self.a_inactive_battlers = []
        self.b_inactive_battlers = []

        self.undo_redo_stack = App.UndoRedoStack(self)

        #Starting settings
        self.title("Custom RPG Calculator")
        self.geometry("1920x1080")
        self.resizable(True, True)
        self.iconbitmap(ico_path)

        #Widget stretch config
        self.columnconfigure(0, weight=15)
        self.columnconfigure(1, weight=15)
        self.columnconfigure(2, weight=15)
        self.columnconfigure(3, weight=15)
        self.columnconfigure(4, weight=15)
        self.columnconfigure(5, weight=15)
        self.columnconfigure(6, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=1)
        self.rowconfigure(3, weight=16)
        self.rowconfigure(4, weight=4)
        self.rowconfigure(5, weight=8)

        self.option_window = None
        self.attack_window = None
        self.heal_window = None
        self.buff_window = None
        self.misc_window = None
        self.status_window = None
        self.swap_window = None
        self.debug_window = None
        self.rng_window = None

        #Need to run the zoom after canvas finishes rendering
        self.after(100, lambda: app.state("zoomed"))

        def import_file(frame, is_a:bool):
            file_path = filedialog.askopenfilename(
                title="Import CSV",
                filetypes=[("CSV files", "*.csv")]
            )

            if file_path:
                try:
                    data_list = []
                    label_list = [] #Name tag list used to manage options menus
                    with open(file_path, "r") as f:
                        data = csv.reader(f)
                        for row in data:
                            new_row=[]
                            for i in range(0,19):
                                if i<2:
                                    new_row.append(row[i])
                                else:
                                    new_row.append(int(row[i]))
                            data_list.append(new_row)
                        if(is_a): 
                            for container in self.a_battler_containers:
                                container.destroy() #Destroys container elements on canvas for new ones
                            for row in data_list:
                                #refactor data from data_list in battler classes
                                battler = bu.Battler(row)

                                #create list of buttons in a or b scrollframe
                                cnt = BattlerContainer(master=frame, app=self)
                                cnt.assignBattler(battler)

                                #add buttons to a list so they can be sorted through
                                self.a_battler_containers.append(cnt)

                                #Add labels to list to be added to options menu
                                label_list.append(battler.label)
                        else:
                            for container in self.b_battler_containers:
                                container.destroy() 
                            for row in data_list:
                                battler = bu.Battler(row)

                                cnt = BattlerContainer(master=frame, app=self)
                                cnt.assignBattler(battler)

                                self.b_battler_containers.append(cnt)

                                label_list.append(battler.label)
                        self.undo_redo_stack.addToUndoList()
                except SyntaxError:
                    messagebox.showerror("Error", "Error: CSV File is incorrectly formated.")
                except ValueError:
                    messagebox.showerror("Error", "Error: Bad type in CSV file. Please reformat.")
                except IndexError:
                    messagebox.showerror("Error", "Error: CSV file is missing data.")
                finally:
                    f.close()
                    if self.attack_window is not None:
                        self.attack_window.destroy()
                    if self.heal_window is not None:
                        self.heal_window.destroy()
                    if self.buff_window is not None:
                        self.buff_window.destroy()
            else:
                messagebox.showerror("Error", "No file selected.")

        def import_inactive_file(is_a:bool):
            file_path = filedialog.askopenfilename(
            title="Import CSV",
            filetypes=[("CSV files", "*.csv")]
            )

            if file_path:
                try:
                    data_list = []
                    with open(file_path, "r") as f:
                        data = csv.reader(f)
                        for row in data:
                            new_row=[]
                            for i in range(0,19):
                                if i<2:
                                    new_row.append(row[i])
                                else:
                                    new_row.append(int(row[i]))
                            data_list.append(new_row)
                        if(is_a):
                            self.a_inactive_battlers = []
                            for row in data_list:
                                battler = bu.Battler(row)
                                self.a_inactive_battlers.append(battler)
                            messagebox.showinfo("Imported", "Inactive Battlers A were Imported.")
                        else:
                            self.b_inactive_battlers = []
                            for row in data_list:
                                battler = bu.Battler(row)
                                self.b_inactive_battlers.append(battler)
                            messagebox.showinfo("Imported", "Inactive Battlers B were Imported.")
                        self.undo_redo_stack.addToUndoList()
                except SyntaxError:
                    messagebox.showerror("Error", "Error: CSV File is incorrectly formated.")
                except ValueError:
                    messagebox.showerror("Error", "Error: Bad type in CSV file. Please reformat.")
                except IndexError:
                    messagebox.showerror("Error", "Error: CSV file is missing data.")
                finally:
                    f.close()
            else:
                messagebox.showerror("Error", "No file selected.")

        def swap_battlers(is_a:bool):
            if is_a:
                if self.a_battler_containers != [] and self.a_inactive_battlers != []:
                    if self.swap_window is None or not self.swap_window.winfo_exists():
                        self.swap_window = SwapFighterWindow(master=self, is_a=True)
                    else:
                        self.swap_window.focus()
                else:
                    messagebox.showerror("Error", "Please import A fighters and A backup fighters first.")
            else:
                if self.b_battler_containers != [] and self.b_inactive_battlers != []:
                    if self.swap_window is None or not self.swap_window.winfo_exists():
                        self.swap_window = SwapFighterWindow(master=self, is_a=False)
                    else:
                        self.swap_window.focus()
                else:
                    messagebox.showerror("Error", "Please import B fighters and B backup fighters first.")

        def undo_redo_callback(undo:bool):
            if undo:
                self.undo_redo_stack.undoButton()
            else:
                self.undo_redo_stack.redoButton()

        def save_callback():
            def battler_to_list(group_number:int, battler:"bu.Battler"):
                bat_list = []
                bat_list.append(group_number)
                bat_list.append(battler.name)
                bat_list.append(battler.label)
                bat_list.append(battler.hp)
                bat_list.append(battler.max_hp)
                bat_list.append(battler.mp)
                bat_list.append(battler.max_mp)
                bat_list.append(battler.strength)
                bat_list.append(battler.magic)
                bat_list.append(battler.defense)
                bat_list.append(battler.agility)
                bat_list.append(battler.luck)
                bat_list.append(battler.slash_resist)
                bat_list.append(battler.strike_resist)
                bat_list.append(battler.pierce_resist)
                bat_list.append(battler.fire_resist)
                bat_list.append(battler.water_resist)
                bat_list.append(battler.lightning_resist)
                bat_list.append(battler.earth_resist)
                bat_list.append(battler.wind_resist)
                bat_list.append(battler.other_resist)
                bat_list.append(battler.attack_level)
                bat_list.append(battler.defense_level)
                bat_list.append(battler.agility_level)
                bat_list.append(battler.formation)
                bat_list.append(battler.guard)
                bat_list.append(battler.charge)
                bat_list.append(battler.status)
                return bat_list

            dir_path = filedialog.askdirectory(title="Select Folder to Save To")

            if dir_path:
                file_name = simpledialog.askstring("Input", "Type Name of Save (Without Extensions)")
                if file_name:
                    file_name += ".csv"
                else:
                    messagebox.showerror('Error', "No save name given.")
                    return

                a_active_battlers = self.getBattlersInList(True)
                b_active_battlers = self.getBattlersInList(False)
                a_inactive_battlers = self.a_inactive_battlers
                b_inactive_battlers = self.b_inactive_battlers
    
                data = []
    
                for bat in a_active_battlers:
                    data.append(battler_to_list(0, bat))
                for bat in b_active_battlers:
                    data.append(battler_to_list(1, bat))
                for bat in a_inactive_battlers:
                    data.append(battler_to_list(2, bat))
                for bat in b_inactive_battlers:
                    data.append(battler_to_list(3, bat))

                file_path = Path(dir_path) / file_name

                with open(file_path, mode="w", newline="", encoding="utf=8") as f:
                    writer = csv.writer(f)
                    writer.writerows(data)
                    messagebox.showinfo("Success", "File successfully saved.")
                    f.close()
            else:
                messagebox.showerror("Error", "No file selected.")

        def load_callback():
            file_path = filedialog.askopenfilename(
                title="Import CSV",
                filetypes=[("CSV files", "*.csv")]
            )

            if file_path:
                try:
                    a_active_battlers = []
                    b_active_battlers = []
                    a_inactive_battlers = []
                    b_inactive_battlers = []

                    with open(file_path, "r") as f:
                        data = csv.reader(f)

                        for row in data:
                            new_row = []
                            direction = int(row[0])
                            for i in range(1,28):
                                if i<3:
                                    new_row.append(row[i]) #Name and tag
                                elif i<24:
                                    new_row.append(int(row[i])) #Number stats
                                elif i<27:
                                    if row[i] == "True": #Booleans
                                        new_row.append(True)
                                    else:
                                        new_row.append(False)
                                else:
                                    new_row.append(row[i]) #Status

                            match direction:
                                case 0:
                                    a_active_battlers.append(new_row)
                                case 1:
                                    b_active_battlers.append(new_row)
                                case 2:
                                    a_inactive_battlers.append(new_row)
                                case 3:
                                    b_inactive_battlers.append(new_row)
                                case _:
                                    print('Load Function: Went nowhere')

                        self.a_inactive_battlers = []
                        self.b_inactive_battlers = []

                        a_label_list = []
                        b_label_list = []

                        for container in self.a_battler_containers:
                            container.destroy() 
                        for row in a_active_battlers:
                            battler = bu.Battler(["", "", 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
                            battler.setAllStats(row)

                            cnt = BattlerContainer(master=self.frame_a, app=self)
                            cnt.assignBattler(battler)

                            self.a_battler_containers.append(cnt)

                            a_label_list.append(battler.label)

                        for container in self.b_battler_containers:
                            container.destroy() 
                        for row in b_active_battlers:
                            battler = bu.Battler(["", "", 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
                            battler.setAllStats(row)

                            cnt = BattlerContainer(master=self.frame_b, app=self)
                            cnt.assignBattler(battler)

                            self.b_battler_containers.append(cnt)
                            
                            b_label_list.append(battler.label)

                        for battler in a_inactive_battlers:
                            new_battler = bu.Battler(["", "", 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
                            new_battler.setAllStats(battler)
                            self.a_inactive_battlers.append(new_battler)

                        for battler in b_inactive_battlers:
                            new_battler = bu.Battler(["", "", 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
                            new_battler.setAllStats(battler)
                            self.b_inactive_battlers.append(new_battler)

                        self.undo_redo_stack.addToUndoList() 
                        messagebox.showinfo("Success", "Save successfully loaded.")
                except SyntaxError:
                    messagebox.showerror("Error", "Error: CSV File is incorrectly formated.")
                except ValueError:
                    messagebox.showerror("Error", "Error: Bad type in CSV file. Please reformat.")
                except IndexError:
                    traceback.print_exc()
                    messagebox.showerror("Error", "Error: CSV file is missing data.")
                finally:
                    f.close()
                    if self.attack_window is not None:
                        self.attack_window.destroy()
                    if self.heal_window is not None:
                        self.heal_window.destroy()
                    if self.buff_window is not None:
                        self.buff_window.destroy()
            else:
                messagebox.showerror("Error", "No file selected.")

        def open_settings():
            if self.option_window is None or not self.option_window.winfo_exists():
                self.option_window = OptionWindow(master=self)
            else:
                self.option_window.focus()

        def attack_menu():
            if self.a_battler_containers != [] and self.b_battler_containers != []:
                if self.attack_window is None or not self.attack_window.winfo_exists():
                    self.attack_window = AttackWindow(master=self)
                else:
                    self.attack_window.focus()
            else:
                messagebox.showerror("Error", "Please import fighters for the A and B dropdowns before pressing the command.")

        def heal_menu():
            if self.a_battler_containers != [] and self.b_battler_containers != []:
                if self.heal_window is None or not self.heal_window.winfo_exists():
                    self.heal_window = HealWindow(master=self)
                else:
                    self.heal_window.focus()
            else:
                messagebox.showerror("Error", "Please import fighters for the A and B dropdowns before pressing the command.")

        def buff_menu():
            if self.a_battler_containers != [] and self.b_battler_containers != []:
                if self.buff_window is None or not self.buff_window.winfo_exists():
                    self.buff_window = BuffWindow(master=self)
                else:
                    self.buff_window.focus()
            else:
                messagebox.showerror("Error", "Please import fighters for the A and B dropdowns before pressing the command.")

        def ele_menu():
            pass

        def status_menu():
            if self.a_battler_containers != [] and self.b_battler_containers != []:
                if self.status_window is None or not self.status_window.winfo_exists():
                    self.status_window = StatusWindow(master=self)
                else:
                    self.status_window.focus()
            else:
                messagebox.showerror("Error", "Please import fighters for the A and B dropdowns before pressing the command.")

        def misc_menu():
            if self.a_battler_containers != [] and self.b_battler_containers != []:
                if self.misc_window is None or not self.misc_window.winfo_exists():
                    self.misc_window = MiscWindow(master=self)
                else:
                    self.misc_window.focus()
            else:
                messagebox.showerror("Error", "Please import fighters for the A and B dropdowns before pressing the command.")

        def debug_menu():
            if self.a_battler_containers != [] and self.b_battler_containers != []:
                if self.debug_window is None or not self.debug_window.winfo_exists():
                    self.debug_window = DebugWindow(master=self)
                else:
                    self.debug_window.focus()
            else:
                messagebox.showerror("Error", "Please import fighters for the A and B dropdowns before pressing the command.")

        def rng_menu():
            if self.rng_window is None or not self.rng_window.winfo_exists():
                self.rng_window = RngWindow(master=self)
            else:
                self.rng_window.focus()

        self.option_button = ctk.CTkButton(master=self, corner_radius=5, text="Settings", command=lambda: open_settings())
        self.option_button.grid(row=0, column=6, padx=20, pady=20)

        self.undo_button = ctk.CTkButton(master=self, corner_radius=5, text="Undo", command=lambda: undo_redo_callback(True))
        self.undo_button.grid(row=0, column=0, padx=20, pady=20, sticky="e")

        self.redo_button = ctk.CTkButton(master=self, corner_radius=5, text="Redo", command=lambda: undo_redo_callback(False))
        self.redo_button.grid(row=0, column=1, padx=20, pady=20, sticky="w")

        self.save_button = ctk.CTkButton(master=self, corner_radius=5, text="Save", command=lambda: save_callback())
        self.save_button.grid(row=0, column=4, padx=20, pady=20, sticky="ew")

        self.load_button = ctk.CTkButton(master=self, corner_radius=5, text="Load", command=lambda: load_callback())
        self.load_button.grid(row=0, column=5, padx=20, pady=20, sticky="ew")

        self.guard_mp_lbl = ctk.CTkLabel(master=self, text="")
        self.guard_mp_lbl.grid(row=1, column=2, padx=20, pady=20)
        self.guardLabelChange()

        self.charge_mp_lbl = ctk.CTkLabel(master=self, text="")
        self.charge_mp_lbl.grid(row=1, column=3, padx=20, pady=20)
        self.chargeLabelChange()

        self.scan_mp_lbl = ctk.CTkLabel(master=self, text="")
        self.scan_mp_lbl.grid(row=1, column=4, padx=20, pady=20)
        self.scanLabelChange()
        
        self.frame_a = ctk.CTkScrollableFrame(master=self, corner_radius=5, border_width=2, border_color="#e6f7ff", fg_color="#3a4b5c")
        self.frame_a.grid(row=3, column=0, columnspan=3, padx=20, pady=20, sticky="nsew") #sticky="nsew" means the frame "sticks" to the 4 directions, north south east west

        self.frame_b = ctk.CTkScrollableFrame(master=self, corner_radius=5, border_width=2, border_color="#e6f7ff", fg_color="#3a4b5c")
        self.frame_b.grid(row=3, column=3, columnspan=3, padx=20, pady=20, sticky="nsew") 

        self.import_but_a = ctk.CTkButton(self, text="Import File for Team A", command=lambda: import_file(self.frame_a, True)) #command must be lambda wrapped to prevent it from executing on start
        self.import_but_a.grid(row=2, column=1, padx=20, pady=20, sticky="new")

        self.import_but_b = ctk.CTkButton(self, text="Import File for Team B", command=lambda: import_file(self.frame_b, False)) 
        self.import_but_b.grid(row=2, column=4, padx=20, pady=20, sticky="new")

        self.import_inactive_but_a = ctk.CTkButton(self, text="Import Team A's Inactive", command=lambda: import_inactive_file(True)) 
        self.import_inactive_but_a.grid(row=2, column=0, padx=20, pady=20, sticky="new")
        self.import_inactive_but_a.grid_propagate(False)

        self.import_inactive_but_b = ctk.CTkButton(self, text="Import Team B's Inactive", command=lambda: import_inactive_file(False)) 
        self.import_inactive_but_b.grid(row=2, column=3, padx=20, pady=20, sticky="new")
        self.import_inactive_but_b.grid_propagate(False)

        self.swap_battlers_but_a = ctk.CTkButton(self, text="Swap A Battlers", command=lambda: swap_battlers(True))
        self.swap_battlers_but_a.grid(row=2, column=2, padx=20, pady=20, sticky="new")
        self.swap_battlers_but_a.grid_propagate(False)

        self.swap_battlers_but_b = ctk.CTkButton(self, text="Swap B Battlers", command=lambda: swap_battlers(False))
        self.swap_battlers_but_b.grid(row=2, column=5, padx=20, pady=20, sticky="new")
        self.swap_battlers_but_b.grid_propagate(False)

        self.atk_button = ctk.CTkButton(master=self, text="Attack", command=lambda: attack_menu())
        self.atk_button.grid(row=4, column=0, padx=20, pady=20, sticky="nsew")

        self.heal_button = ctk.CTkButton(master=self, text="Heal", command=lambda: heal_menu())
        self.heal_button.grid(row=4, column=1, padx=20, pady=20, sticky="nsew")

        self.buff_button = ctk.CTkButton(master=self, text="Buff/Debuff", command=lambda: buff_menu())
        self.buff_button.grid(row=4, column=2, padx=20, pady=20, sticky="nsew")

        self.charge_button = ctk.CTkButton(master=self, text="Element Change", command=lambda: ele_menu())
        self.charge_button.grid(row=4, column=3, padx=20, pady=20, sticky="nsew")

        self.status_button = ctk.CTkButton(master=self, text="Status", command=lambda: status_menu())
        self.status_button.grid(row=4, column=4, padx=20, pady=20, sticky="nsew")

        self.misc_button = ctk.CTkButton(master=self, text="Miscellaneous", command=lambda: misc_menu())
        self.misc_button.grid(row=4, column=5, padx=20, pady=20, sticky="nsew")

        self.debug_button = ctk.CTkButton(master=self, text="Debug/Items", command=lambda: debug_menu())
        self.debug_button.grid(row=5, column=0, padx=20, pady=20, sticky="ew")

        self.rng_button = ctk.CTkButton(master=self, text="RNG", command=lambda: rng_menu())
        self.rng_button.grid(row=5, column=1, padx=20, pady=20, sticky="ew")

        self.log_container = ctk.CTkScrollableFrame(master=self, orientation="horizontal", corner_radius=10, border_width=2, border_color="#e6f7ff", fg_color="#3a4b5c")
        self.log_container.grid(row=5, column=2, columnspan=5, padx=20, pady=20, sticky="nsew")

        self.log_console = ctk.CTkLabel(master=self.log_container, text="", justify="center", font=("Roboto", 18))
        self.log_console.pack(expand=True, anchor="center", padx=20, pady=20)

    def findBattler(self, tag:str, is_a:bool):
        if is_a:
            for cont in self.a_battler_containers:
                if cont.battler.label == tag:
                    return cont.battler
        else:
            for cont in self.b_battler_containers:
                if cont.battler.label == tag:
                    return cont.battler

    def findBattlerInactive(self, tag:str, is_a:bool):
        if is_a:
            for battler in self.a_inactive_battlers:
                if battler.label == tag:
                    return battler
        else:
            for battler in self.b_inactive_battlers:
                if battler.label == tag:
                    return battler

    def findName(self, tag:str):
        for cont in self.a_battler_containers:
            if cont.battler.label == tag:
                return cont.battler.name
        for cont in self.b_battler_containers:
            if cont.battler.label == tag:
                return cont.battler.name

    def findNameInactive(self, tag:str):
        for battler in self.a_inactive_battlers:
            if battler.label == tag:
                return battler.name
        for battler in self.b_inactive_battlers:
            if battler.label == tag:
                return battler.name

    def changeBattlerInfo(self, tag:str, is_a:bool, new_battler:"bu.Battler"):
        if is_a:
            for cont in self.a_battler_containers:
                if cont.battler.label == tag:
                    cont.assignBattler(new_battler)
        else:
            for cont in self.b_battler_containers:
                if cont.battler.label == tag:
                    cont.assignBattler(new_battler)

    def changeInactiveBattlerInfo(self, tag:str, is_a:bool, new_battler:"bu.Battler"):
        if is_a:
            for i in range(len(self.a_inactive_battlers)):
                if self.a_inactive_battlers[i].label == tag:
                    self.a_inactive_battlers[i] = new_battler
        else:
            for i in range(len(self.b_inactive_battlers)):
                if self.b_inactive_battlers[i].label == tag:
                    self.b_inactive_battlers[i] = new_battler

    def getBattlersInList(self, is_a:bool):
        battler_list = []
        if is_a:
            for cont in self.a_battler_containers:
                battler_list.append(cont.battler)
        else:
            for cont in self.b_battler_containers:
                battler_list.append(cont.battler)
        return battler_list

    def getBattlerLabelsInList(self, is_a:bool):
        battler_list = []
        if is_a:
            for cont in self.a_battler_containers:
                battler_list.append(cont.battler.label)
        else:
            for cont in self.b_battler_containers:
                battler_list.append(cont.battler.label)
        return battler_list

    def getBattlerLabelsInInactive(self, is_a:bool):
        label_list = []
        if is_a:
            for battler in self.a_inactive_battlers:
                label_list.append(battler.label)
        else:
            for battler in self.b_inactive_battlers:
                label_list.append(battler.label)
        return label_list

    def getAllBattlerLabels(self):
        battler_list = []
        for cont in self.a_battler_containers:
            battler_list.append(cont.battler.label)
        for cont in self.b_battler_containers:
            battler_list.append(cont.battler.label)
        return battler_list

    def findBattlerFromAll(self, tag:str):
        for cont in self.a_battler_containers:
            if cont.battler.label == tag:
                return cont.battler
        for cont in self.b_battler_containers:
            if cont.battler.label == tag:
                return cont.battler

    def changeBattlerInfoFromAll(self, tag:str, new_battler:"bu.Battler"):
        for cont in self.a_battler_containers:
            if cont.battler.label == tag:
                cont.assignBattler(new_battler)
        for cont in self.b_battler_containers:
            if cont.battler.label == tag:
                cont.assignBattler(new_battler)

    def changeBattlerListInfo(self, is_a:bool, new_battlers:list["bu.Battler"]):
        if is_a:
            for i in range(len(new_battlers)):
                self.a_battler_containers[i].assignBattler(new_battlers[i])
        else:
            for i in range(len(new_battlers)):
                self.b_battler_containers[i].assignBattler(new_battlers[i])

    def changeBattlersInactive(self, is_a:bool, new_battlers:list["bu.Battler"]):
        if is_a:
            self.a_inactive_battlers = new_battlers
        else:
            self.b_inactive_battlers = new_battlers

    def swapBattler(self, active_tag:str, inactive_tag:str, is_a:bool):
        active = self.findBattler(active_tag, is_a)
        inactive = self.findBattlerInactive(inactive_tag, is_a)

        if type(inactive) == bu.Battler:
            self.changeBattlerInfo(active_tag, is_a, inactive)

        if type(active) == bu.Battler:
            self.changeInactiveBattlerInfo(inactive_tag, is_a, active)

    def undoRedoChangeBattlers(self, new_battlers_all):
        self.changeBattlerListInfo(True, new_battlers_all[0])
        self.changeBattlerListInfo(False, new_battlers_all[1])
        self.changeBattlersInactive(True, new_battlers_all[2])
        self.changeBattlersInactive(False, new_battlers_all[3])
        self.log_console.configure(text=new_battlers_all[4])

    def guardLabelChange(self):
        s = ""
        percent = b_settings.getGuardMp() * 100
        s += "Guard MP Gain: " + str(percent) + "% MaxMP"
        self.guard_mp_lbl.configure(text=s)

    def chargeLabelChange(self):
        s = ""
        s += "Charge MP Cost: " + str(b_settings.getChargeMp())
        self.charge_mp_lbl.configure(text=s)

    def scanLabelChange(self):
        s = ""
        s += "Scan MP Cost: " + str(b_settings.getScanMp())
        self.scan_mp_lbl.configure(text=s)

#This runs the app. 
#__name__ = "__main__" makes sure this only runs if called directly from this file
if __name__ == "__main__":
    app = App()
    app.mainloop()