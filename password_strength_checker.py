
import wx
import re

class PasswordStrengthChecker(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Password Strength Checker", size=(1000, 800))
        self.SetMinSize((900, 700))
        
        # Colors
        self.bg_color = wx.Colour(30, 30, 30)
        self.fg_color = wx.Colour(240, 240, 240)
        self.input_bg = wx.Colour(45, 45, 45)
        self.dim_color = wx.Colour(160, 160, 160)
        self.success_color = wx.Colour(46, 204, 113)
        self.error_color = wx.Colour(231, 76, 60)
        self.weak_color = wx.Colour(231, 76, 60)
        self.medium_color = wx.Colour(243, 156, 18)
        self.good_color = wx.Colour(52, 152, 219)
        self.strong_color = wx.Colour(46, 204, 113)

        # Main Panel
        self.panel = wx.Panel(self)
        self.panel.SetBackgroundColour(self.bg_color)
        
        # Main Layout
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        content_sizer = wx.BoxSizer(wx.VERTICAL)

        # Title
        title = wx.StaticText(self.panel, label="Password Strength Checker")
        title_font = wx.Font(32, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        title.SetFont(title_font)
        title.SetForegroundColour(self.fg_color)
        content_sizer.Add(title, flag=wx.ALIGN_CENTER | wx.BOTTOM, border=50)

        # Input Section
        self.input_sizer = wx.BoxSizer(wx.VERTICAL)
        
        lbl_entry = wx.StaticText(self.panel, label="Enter Password")
        lbl_entry.SetForegroundColour(self.dim_color)
        lbl_entry.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        self.input_sizer.Add(lbl_entry, flag=wx.BOTTOM, border=10)

        self.password_entry = wx.TextCtrl(self.panel, style=wx.TE_PASSWORD | wx.BORDER_SIMPLE)
        self.password_entry.SetBackgroundColour(self.input_bg)
        self.password_entry.SetForegroundColour(self.fg_color)
        self.password_entry.SetFont(wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        self.password_entry.SetMinSize((-1, 50))
        self.input_sizer.Add(self.password_entry, flag=wx.EXPAND | wx.BOTTOM, border=15)

        self.show_password_cb = wx.CheckBox(self.panel, label=" Show Password")
        self.show_password_cb.SetForegroundColour(self.dim_color)
        self.show_password_cb.SetFont(wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        self.input_sizer.Add(self.show_password_cb, flag=wx.ALIGN_LEFT)

        self.password_value = ""

        content_sizer.Add(self.input_sizer, flag=wx.EXPAND | wx.BOTTOM, border=50)

        # Strength Section
        strength_sizer = wx.BoxSizer(wx.VERTICAL)
        
        lbl_strength_row = wx.BoxSizer(wx.HORIZONTAL)
        lbl_strength = wx.StaticText(self.panel, label="Strength: ")
        lbl_strength.SetForegroundColour(self.fg_color)
        lbl_strength.SetFont(wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        
        self.strength_value = wx.StaticText(self.panel, label="")
        self.strength_value.SetFont(wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
        lbl_strength_row.Add(lbl_strength)
        lbl_strength_row.Add(self.strength_value, flag=wx.LEFT, border=10)
        
        strength_sizer.Add(lbl_strength_row, flag=wx.BOTTOM, border=15)
        
        self.progress_bar = wx.Gauge(self.panel, range=100, size=(-1, 8))
        strength_sizer.Add(self.progress_bar, flag=wx.EXPAND)
        
        content_sizer.Add(strength_sizer, flag=wx.EXPAND | wx.BOTTOM, border=50)

        # Requirements Section
        req_sizer = wx.BoxSizer(wx.VERTICAL)
        
        req_header = wx.StaticText(self.panel, label="REQUIREMENTS")
        req_header.SetForegroundColour(wx.Colour(100, 100, 100))
        req_header.SetFont(wx.Font(11, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        req_sizer.Add(req_header, flag=wx.BOTTOM, border=20)

        self.requirement_labels = {}
        reqs = [
            ("length", "At least 8 characters"),
            ("uppercase", "At least one uppercase letter"),
            ("lowercase", "At least one lowercase letter"),
            ("digit", "At least one digit"),
            ("special", "At least one special character (!@#$%^&*)")
        ]
        
        for key, text in reqs:
            lbl = wx.StaticText(self.panel, label=f"○  {text}")
            lbl.SetForegroundColour(self.dim_color)
            lbl.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
            self.requirement_labels[key] = lbl
            req_sizer.Add(lbl, flag=wx.BOTTOM, border=12)

        content_sizer.Add(req_sizer, flag=wx.EXPAND)

        main_sizer.Add(content_sizer, 1, wx.EXPAND | wx.ALL, border=80)
        self.panel.SetSizer(main_sizer)

        self.password_entry.Bind(wx.EVT_TEXT, self.check_password_strength)
        self.show_password_cb.Bind(wx.EVT_CHECKBOX, self.toggle_password_visibility)
        
        self.Centre()
        self.Show()

    def toggle_password_visibility(self, event):
        current_value = self.password_value
        cursor_pos = self.password_entry.GetInsertionPoint()
        
        self.input_sizer.Detach(self.password_entry)
        self.password_entry.Destroy()
        
        if self.show_password_cb.IsChecked():
            style = wx.TE_LEFT | wx.BORDER_SIMPLE
        else:
            style = wx.TE_PASSWORD | wx.BORDER_SIMPLE
        
        self.password_entry = wx.TextCtrl(self.panel, style=style, value=current_value)
        self.password_entry.SetBackgroundColour(self.input_bg)
        self.password_entry.SetForegroundColour(self.fg_color)
        self.password_entry.SetFont(wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_NORMAL))
        self.password_entry.SetMinSize((-1, 50))
        
        if cursor_pos <= len(current_value):
            self.password_entry.SetInsertionPoint(cursor_pos)
        
        self.input_sizer.Insert(1, self.password_entry, flag=wx.EXPAND | wx.BOTTOM, border=15)
        self.password_entry.Bind(wx.EVT_TEXT, self.check_password_strength)
        self.panel.Layout()
        self.password_entry.SetFocus()

    def check_password_strength(self, event=None):
        password = self.password_entry.GetValue()
        self.password_value = password
        
        if not password:
            self.strength_value.SetLabel("")
            self.progress_bar.SetValue(0)
            self.reset_requirements()
            return

        checks = {
            "length": len(password) >= 8,
            "uppercase": bool(re.search(r"[A-Z]", password)),
            "lowercase": bool(re.search(r"[a-z]", password)),
            "digit": bool(re.search(r"\d", password)),
            "special": bool(re.search(r"[!@#$%^&*]", password)),
        }

        for key, label in self.requirement_labels.items():
            text = label.GetLabel()[3:]
            if checks[key]:
                label.SetLabel(f"●  {text}")
                label.SetForegroundColour(self.success_color)
            else:
                label.SetLabel(f"○  {text}")
                label.SetForegroundColour(self.dim_color)

        score = sum(checks.values())
        
        if score <= 2:
            strength = "Weak"
            color = self.weak_color
            prog = 25
        elif score == 3:
            strength = "Medium"
            color = self.medium_color
            prog = 50
        elif score == 4:
            strength = "Good"
            color = self.good_color
            prog = 75
        else:
            strength = "Strong"
            color = self.strong_color
            prog = 100
            
        self.strength_value.SetLabel(strength)
        self.strength_value.SetForegroundColour(color)
        self.progress_bar.SetValue(prog)

    def reset_requirements(self):
        for label in self.requirement_labels.values():
            text = label.GetLabel()[3:]
            label.SetLabel(f"○  {text}")
            label.SetForegroundColour(self.dim_color)

if __name__ == "__main__":
    app = wx.App(False)
    PasswordStrengthChecker()
    app.MainLoop()

