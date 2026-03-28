from django.db import models

# Create your models here.
class HeroSection(models.Model):
  Hbanner = models.ImageField(upload_to='photo/herosection',blank=True)
  Hheading = models.CharField(max_length=150,blank=True)
  Hdescription = models.TextField(max_length=255,blank=True)
  Hname = models.CharField(max_length=20,unique= True)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  
  def __str__(self):
    return self.Hname
  
  class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Section"
# This model is for tab of HVACServiceSection
  
class HVACServiceSection(models.Model):
    small_title = models.CharField(max_length=50, blank=True)
    heading = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    main_image = models.ImageField(upload_to="services/section/", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.heading
      
class HVACServiceItem(models.Model):
    section = models.ForeignKey(
        HVACServiceSection,
        on_delete=models.CASCADE,
        related_name="items"
    )

    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to="services/items/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        
        
# This model is for third section of about

class AboutSection(models.Model):

    heading = models.CharField(max_length=200)
    description = models.TextField()

    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)

    # features
    feature1_title = models.CharField(max_length=100, blank=True)
    feature1_icon = models.ImageField(upload_to="about/icons/", blank=True)

    feature2_title = models.CharField(max_length=100, blank=True)
    feature2_icon = models.ImageField(upload_to="about/icons/", blank=True)

    # gallery images
    image1 = models.ImageField(upload_to="about/gallery/", blank=True)
    image2 = models.ImageField(upload_to="about/gallery/", blank=True)
    image3 = models.ImageField(upload_to="about/gallery/", blank=True)
    image4 = models.ImageField(upload_to="about/gallery/", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.heading 
    class Meta:
      verbose_name = "About Section"
      verbose_name_plural = "About Section"
      
#==============Fact Section=====================
      
class FactSection(models.Model):
    background_image = models.ImageField(upload_to="facts/section/")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return "Facts Section"
    
class FactItem(models.Model):
    section = models.ForeignKey(
        FactSection,
        on_delete=models.CASCADE,
        related_name="items"
    )

    title = models.CharField(max_length=150)        # Happy Clients
    count = models.PositiveIntegerField()           # 1234
    wow_delay = models.CharField(max_length=10, default="0.1s")  # animation delay
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        
        
#=======Why choose Us==========#

class FeatureSection(models.Model):
    heading = models.CharField(max_length=250)
    description = models.TextField()
    right_image = models.ImageField(upload_to="features/section/")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading
    
class FeatureItem(models.Model):
    section = models.ForeignKey(
        FeatureSection,
        on_delete=models.CASCADE,
        related_name="items"
    )

    icon = models.ImageField(upload_to="features/icons/")
    title = models.CharField(max_length=150)
    description = models.TextField()
    wow_delay = models.CharField(max_length=10, default="0.1s")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]        
        
#================Service Offering=======================

class OfferingSection(models.Model):
    heading = models.CharField(max_length=250)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading
    
class OfferingItem(models.Model):
    section = models.ForeignKey(
        OfferingSection,
        on_delete=models.CASCADE,
        related_name="items"
    )

    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to="offerings/")
    icon = models.ImageField(upload_to="offerings/icons/")
    wow_delay = models.CharField(max_length=10, default="0.1s")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        
#=======Creating Models for Quotes Section===============

class QuoteSection(models.Model):
    heading = models.CharField(max_length=250)
    description = models.TextField()

    left_background = models.ImageField(upload_to="quote/section/")
    right_background = models.ImageField(upload_to="quote/section/")

    button_text = models.CharField(max_length=100, default="More Details")
    button_link = models.URLField(blank=True, null=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading
    
class Enquiry(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    mobile = models.CharField(max_length=20)
    service_type = models.CharField(max_length=150)
    message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
#========== Model for Team Member ================

class TeamMember(models.Model):
    name = models.CharField(max_length=150)
    designation = models.CharField(max_length=150)
    photo = models.ImageField(upload_to="team/")
    
    facebook = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    instagram = models.URLField(blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name 
    
#=========== Model for Testimonial ================

class Testimonial(models.Model):
    name = models.CharField(max_length=150)
    profession = models.CharField(max_length=150, blank=True)
    photo = models.ImageField(upload_to="testimonials/")
    message = models.TextField()

    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.name    
    
#==================================================== 
# Model for About us Page Intro Section 
# ===================================================

class AboutPageIntro(models.Model):
    heading = models.CharField(max_length=200)
    description = models.TextField()

    main_image = models.ImageField(upload_to="about/")
    circle_image = models.ImageField(upload_to="about/")

    years_experience = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.heading

class AboutPageFeature(models.Model):
    about = models.ForeignKey(
        AboutPageIntro,   
        on_delete=models.CASCADE,
        related_name="features"
    )

    title = models.CharField(max_length=150)
    icon = models.ImageField(upload_to="about/icons/")
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

#===========================================================
# Model for clientel logo
#===========================================================

class Client(models.Model):
    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="clients/")
    website = models.URLField(blank=True)

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name
    
#=============================================================
# Model for Service Page First section
#=============================================================

class ServiceSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=250)
    background_image = models.ImageField(upload_to="services/background/")

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class ServiceItem(models.Model):
    section = models.ForeignKey(
        ServiceSection,
        on_delete=models.CASCADE,
        related_name="services"
    )

    icon_image = models.ImageField(upload_to="services/icons/")
    title = models.CharField(max_length=150)
    description = models.TextField()

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title