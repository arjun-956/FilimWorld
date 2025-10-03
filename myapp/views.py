from django.shortcuts import render,redirect
from django.views.generic import View
from  myapp.models import FiliWorld,Cast
from myapp.forms import CastForm

# Create your views here.

# filims listing
# url:lhost:8000/films/all
# methode: get


class FiliListView(View):

    def get(self,request,*args,**kwargs):

        # to fetchall fli recordes from filiword table
        # qs=model.objects.all()

        qs=FiliWorld.objects.all()

        return render(request,"fili_list.html",{"films":qs})
    
# url:lhost:8000/film/create
# method get post
    
class FiliCreateView(View):

    def get(self,request,*args,**kwargs):

        return render(request,"fili_create.html")


    def post(self,request,*args,**kwargs):

        title_box_value=request.POST.get("title_box")
        year_box_value=request.POST.get("year_box")
        genre_box_value=request.POST.get("genre_box")
        directer_box_value=request.POST.get("direc_box")
        tag_box_value=request.POST.get("tag_box")
        songs_box_value=request.POST.get("songs_box")
        lang_box_value=request.POST.get("lang_box")
        trend_box_value=request.POST.get("trend_box")
        # print(f"title={title_box_value} ,year={year_box_value},genre={genre_box_value},directer={directer_box_value}")
        # print(f"tag={tag_box_value},songs={songs_box_value},languge={lang_box_value},trend={trend_box_value}")
         # request.post is adictionary

        # Orm Query to cerate

        # modelname.objects.create
        # name modelname valuve in btitlebox_value

        FiliWorld.objects.create(

            title=title_box_value,
            year=year_box_value,
            genre=genre_box_value,
            directer=directer_box_value,
            tags=tag_box_value,
            songs=songs_box_value,
            language=lang_box_value,
            is_trending=trend_box_value


        )

        return redirect("flm-list")
    
# fili detail
# url:lh/8000/films/{pk}/primey ky
# method :get


class FiliDetailView(View):

    def get(self,request,*args,**kwargs):
        # print(kwargs)
        #kwrgs recive url perameter as dictionary= {pk-3}-passig id pk is key


        id=kwargs.get("pk")

        # omrto get id  kwrags fo fetching film  with id
        # modelname.objects.get(id)

        qs=FiliWorld.objects.get(id=id)

        return render(request,"films_detail.html",{"film":qs})
    
# filideleteview
# url:lhost:8000/<int:pk>/remove/

class FiliDeleteView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get('pk')

        FiliWorld.objects.get(id=id).delete()

        return redirect('flm-list')


# upadte view
# url:lhost/8000/<int:pk>/update
# methode:get:post

class FiliupdateView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        flm_obj=FiliWorld.objects.get(id=id)

        return render(request,"film_edit.html",{"film":flm_obj})
    
    def post(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        FiliWorld.objects.filter(id=id).update(

          title=request.POST.get("title"),
          year=request.POST.get("year"),
          genre=request.POST.get("genre"),
          directer=request.POST.get("directer"),
          tags=request.POST.get("tags"),
          songs=int(request.POST.get("songs")),
          language=request.POST.get("language"),
          is_trending=request.POST.get("is_trending"),

        )

        return redirect("flm-list")
    
# film view complieted
# url:localHost:8000/add/
# methode:get
class CastAddView(View):

    def get(self,request,*args,**kwargs):

        form_instance=CastForm()

        return render(request,"cast_create.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):
        # pritnt request.post)

        form_instance=CastForm(request.POST)

        if form_instance.is_valid():

            #   print(form_instance.cleaned_data)

            data=form_instance.cleaned_data

            Cast.objects.create(**data)

            return redirect("cst-all")

        return render(request,"cast_create.html")


# url /localhost8000/all/

class CastLIstView(View):

    def get(self,request,*args,**kwargs):

        qs=Cast.objects.all()

        return render(request,"cast_list.html",{'casts':qs})
    

# cast update view
# method:get,post
# url-8000/<int:pk>/change

class castUpdateView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        cast_object=Cast.objects.get(id=id) #quary set 

        data={
            "cast":cast_object.cast,
            "actor":cast_object.actor,
            "acterss":cast_object.acterss,
            "num_actors":cast_object.num_actors,
            "musician":cast_object.musician

        }

        form_instance=CastForm(initial=data)

        return render(request,"cast_edit.html",{"form":form_instance})
    
    def post(self,request,*args,**kwargs):

        id=kwargs.get('pk')

        form_instance=CastForm(request.POST)

        if form_instance.is_valid():

            data=form_instance.cleaned_data

            Cast.objects.filter(id=id).update(**data)

            return redirect("cst-all")
        
        else:
            return render(request,"cast_edit.html",{"form":form_instance})
            

            


    


    

    

       




   














    

    
