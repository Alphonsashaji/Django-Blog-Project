from datetime import date

from django.shortcuts import render

all_posts = [
    {
    "slug":"exploring-technology",
    "image":"tech.png",
    "author":"Alphonsa",
    "date":date(2026,3,12),
    "title":"My Journey in Technology",
    "excerpt":"""I enjoy exploring technology through programming and
            data analytics. Learning how to build projects and
            analyze data to discover meaningful insights makes
            the journey even more exciting for me.""",
    "content":"""
        I enjoy exploring technology by building projects and learning how different tools and technologies 
        work together. Programming allows me to turn ideas into real applications, while data analytics helps 
        me understand patterns and insights hidden within data.

        Through continuous learning and hands-on practice, I aim to strengthen my skills in both development 
        and data analysis. I believe that combining technical knowledge with analytical thinking can help 
        create meaningful solutions and improve decision-making.

        I am always curious to explore new technologies, experiment with ideas, and keep improving my skills. 
        This journey of learning and building motivates me to grow as a technology professional while contributing 
        to real-world projects in the future.
    """
    },

    {
    "slug":"exploring-world",
    "image":"travell.png",
    "author":"Alphonsa",
    "date":date(2026,3,12),
    "title":"Dreaming of Exploring the World",
    "excerpt":"""I have a dream of traveling
                    to different places and experiencing the beauty
                    of the world. Discovering new cultures, landscapes
                    and stories is something that truly inspires me.""",
    "content":"""
        Traveling has always been a dream that excites and inspires me. The idea of visiting new places, 
        experiencing different cultures, and seeing the beauty of nature around the world is something 
        I truly look forward to. Every place has its own stories, traditions, and perspectives that make 
        the journey meaningful.

        Exploring new landscapes and meeting people from different backgrounds helps broaden our understanding 
        of the world. It allows us to appreciate diversity and learn from the experiences of others. 
        These moments often become the most memorable parts of any journey.

        For me, travel is not just about visiting destinations but about collecting experiences and stories 
        along the way. Each place explored becomes a reminder of how vast and beautiful the world truly is.
    """
    },

    {
"slug":"joining-dance-studio",
"image":"dance.png",
"author":"Alphonsa",
"date":date(2026,3,10),
"title":"Finding Joy in Art Form: Dance",
"excerpt":"""Recently, I started exploring dance by joining a dance studio.
Learning new moves, rhythms and expressions has been an exciting
experience that allows me to express creativity beyond technology.""",
"content":"""
Joining a dance studio has been a refreshing experience for me. It is
something completely different from the world of programming and
technology, yet it brings a lot of joy and energy into my routine.

Dance allows me to express emotions, creativity and confidence through
movement. Learning different steps and improving gradually makes the
journey both fun and rewarding.

Balancing creative activities like dance with my professional learning
reminds me that growth is not only about skills but also about enjoying
the experiences that make life vibrant and meaningful.
"""
},

    {
"slug":"learning-pickleball",
"image":"pickle_ball.png",
"author":"Alphonsa",
"date":date(2026,3,9),
"title":"Looking Forward to Learning Pickleball",
"excerpt":"""I would love to get the opportunity to learn pickleball someday.
Trying a new sport like this feels exciting and is something
I truly look forward to experiencing.""",
"content":"""
One sport I would really like to learn in the future is pickleball. It
looks fun, energetic and a great way to stay active while enjoying the
game. Getting the opportunity to try something new like this is always
exciting.

Learning a new sport would also be a chance to improve coordination,
focus and teamwork while having fun at the same time. Experiences like
these help build confidence and encourage us to step outside our
comfort zones.

I hope to someday get the chance to learn and play pickleball, explore
the sport more deeply and enjoy the excitement that comes with trying
something completely new.
"""
},

]

def get_date(post):
    return post['date']


def starting_page(request):
    sorted_posts = sorted(all_posts, key=get_date)
    latest_posts = sorted_posts[-3:]  #to grab the last 3 items(posts)
    return render(request, "blog/index.html" ,{
        "posts": latest_posts
    })

def posts(request):
    return render(request, "blog/all-posts.html",{
        "all_posts": all_posts
    })

def post_detail(request, slug):
    identified_post = next(post for post in all_posts if post['slug']==slug)
    return render(request, "blog/post-detail.html",{
        "post": identified_post
    })
